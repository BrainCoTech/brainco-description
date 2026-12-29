"""Apply the backtrim v4 collision settings to imported Revo3 hands.

Adapted from the v4 package's ``isaaclab_collision_setup.py``. Both hands
are recognized by mesh names, including when fixed links have been merged.
Other robot colliders keep their existing settings.
"""

import math
import re
import xml.etree.ElementTree as ET


_HAND_NAME = re.compile(r"^(left|right)_(?:hand|palm|thumb|index|middle|ring|little)_")
_PALM_NAME = re.compile(r"^(left|right)_palm_backtrim_v2$")
_THUMB_NAME = re.compile(r"^cmr_v4_(\d{2})$")
_EXPLICIT_HULL_NAME = re.compile(r".*_hull_\d{3}$")
_PALM_ATTRIBUTES = {
    "shrinkWrap": True,
    "minThickness": 0.0001,
    "errorPercentage": 0.01,
    "voxelResolution": 8000000,
    "maxConvexHulls": 32,
    "hullVertexLimit": 128,
}


def explicit_hull_count(urdf_path):
    """Count URDF collision geoms backed by explicit pre-decomposed *_hull_NNN meshes."""
    count = 0
    for col in ET.parse(urdf_path).findall(".//collision"):
        name = col.get("name") or ""
        mesh = col.find("geometry/mesh")
        stem = ""
        if mesh is not None and mesh.get("filename"):
            stem = mesh.get("filename").rsplit("/", 1)[-1].rsplit(".", 1)[0]
        if _EXPLICIT_HULL_NAME.fullmatch(name) or _EXPLICIT_HULL_NAME.fullmatch(stem):
            count += 1
    return count


def all_explicit_hulls(urdf_path):
    """Return True when a URDF has >=1 collisions and every one is an explicit *_hull_NNN mesh."""
    total = len(ET.parse(urdf_path).findall(".//collision"))
    return total > 0 and explicit_hull_count(urdf_path) == total


def _collect(stage, robot_prim_path):
    from pxr import Usd, UsdPhysics

    root = stage.GetPrimAtPath(robot_prim_path) if robot_prim_path else stage.GetPseudoRoot()
    if not root:
        raise ValueError(f"Robot prim does not exist: {robot_prim_path}")
    prims = list(Usd.PrimRange(root, Usd.TraverseInstanceProxies()))
    hands = {}
    for prim in prims:
        if not prim.HasAPI(UsdPhysics.CollisionAPI):
            continue
        # The URDF importer puts meshes below <link>/collisions/<mesh>/... .
        names = []
        parent = prim
        while parent and parent != root and parent.GetName() != "collisions":
            names.append(parent.GetName())
            parent = parent.GetParent()
        if not parent or parent.GetName() != "collisions":
            continue
        link = parent.GetParent()
        mesh_side = next((m.group(1) for name in names if (m := _HAND_NAME.match(name))), None)
        link_match = _HAND_NAME.match(link.GetName())
        side = mesh_side or (link_match.group(1) if link_match else None)
        palm = any(_PALM_NAME.fullmatch(name) for name in names)
        thumb = next((m.group(1) for name in names if (m := _THUMB_NAME.fullmatch(name))), None)
        if side is None:
            if thumb is not None:
                raise RuntimeError(f"Cannot identify hand side for {prim.GetPath()}")
            continue
        # Sibling links share a robot container. This separates the same side
        # of different robots while sharing a group for merged hand links.
        key = (link.GetParent().GetPath(), side)
        hand = hands.setdefault(key, {"colliders": [], "palms": [], "thumbs": []})
        hand["colliders"].append(prim.GetPath())
        if palm:
            hand["palms"].append(prim.GetPath())
        if thumb is not None:
            hand["thumbs"].append((prim.GetPath(), thumb))

    hands = {key: hand for key, hand in hands.items() if hand["palms"] or hand["thumbs"]}
    for (container, side), hand in hands.items():
        if len(hand["palms"]) != 1:
            raise RuntimeError(f"Expected one v4 palm for {container} ({side}), found {len(hand['palms'])}")
        hull_ids = {index for _, index in hand["thumbs"]}
        if len(hand["thumbs"]) != 32 or hull_ids != {f"{i:02d}" for i in range(32)}:
            raise RuntimeError(
                f"Expected 32 distinct v4 thumb hulls (00..31) for {container} ({side}), "
                f"found {len(hand['thumbs'])}: {sorted(hull_ids)}"
            )

    articulations = {
        prim.GetPath()
        for prim in prims
        if prim.HasAPI(UsdPhysics.ArticulationRootAPI)
        and any(prim.GetPath().HasPrefix(container) for container, _ in hands)
    }
    if hands and not articulations:
        raise RuntimeError("Revo3 v4 hand colliders were found, but their articulation root was not found")
    return hands, articulations


def _make_editable(stage, paths):
    # De-instance only ancestors of prims that will receive overrides. Visual
    # geometry can remain instanced. Re-fetch after each change to composition.
    prefixes = {prefix for path in paths for prefix in path.GetPrefixes()}
    for path in sorted(prefixes, key=lambda p: p.pathElementCount):
        prim = stage.GetPrimAtPath(path)
        if prim and prim.IsInstance():
            prim.SetInstanceable(False)


def _collect_explicit_hulls(stage, robot_prim_path, expected_count=None):
    from pxr import Usd, UsdGeom, UsdPhysics

    root = stage.GetPrimAtPath(robot_prim_path) if robot_prim_path else stage.GetPseudoRoot()
    if not root:
        raise ValueError(f"Robot prim does not exist: {robot_prim_path}")
    prims = list(Usd.PrimRange(root, Usd.TraverseInstanceProxies()))
    hulls = []
    for prim in prims:
        if not prim.IsA(UsdGeom.Mesh):
            continue
        parts = str(prim.GetPath()).split("/")
        if any(_EXPLICIT_HULL_NAME.fullmatch(p) for p in parts) and (
            "collisions" in parts or prim.HasAPI(UsdPhysics.CollisionAPI)
        ):
            hulls.append(prim.GetPath())
    if expected_count is not None and len(hulls) != expected_count:
        raise RuntimeError(
            f"Explicit convex hull count mismatch during USD import: {len(hulls)} != {expected_count}"
        )
    articulations = {
        prim.GetPath()
        for prim in prims
        if prim.HasAPI(UsdPhysics.ArticulationRootAPI)
    } if hulls else set()
    return hulls, articulations


def _summary(hands, explicit_hulls=()):
    summary = {
        "hand_count": len(hands),
        "palm_colliders_configured": sum(len(h["palms"]) for h in hands.values()),
        "thumb_hulls_configured": sum(len(h["thumbs"]) for h in hands.values()),
        "contact_colliders_configured": sum(len(h["colliders"]) for h in hands.values()),
    }
    if explicit_hulls:
        summary["explicit_convex_hulls_configured"] = len(explicit_hulls)
    return summary


def apply_collision_settings(stage, robot_prim_path=None, expected_explicit_hulls=None):
    """Apply v4 settings in the current edit target; return configured counts.

    Handles both 21-DoF backtrim_v4 hands (palm decomposition + 32 thumb hulls)
    and explicit pre-decomposed convex hull hands (*_hull_NNN, e.g. Revo3 13-DoF).
    Stages without matching Revo3 colliders are unchanged.
    """
    hands, articulations = _collect(stage, robot_prim_path)
    explicit_hulls, explicit_articulations = _collect_explicit_hulls(
        stage, robot_prim_path, expected_count=expected_explicit_hulls
    )
    if not hands and not explicit_hulls:
        return _summary(hands, explicit_hulls)

    from pxr import PhysxSchema, Sdf, UsdPhysics

    all_articulations = articulations | explicit_articulations
    editable_paths = (
        list(all_articulations)
        + [p for h in hands.values() for p in h["colliders"]]
        + list(explicit_hulls)
    )
    _make_editable(stage, editable_paths)
    for path in all_articulations:
        PhysxSchema.PhysxArticulationAPI.Apply(stage.GetPrimAtPath(path)).CreateEnabledSelfCollisionsAttr(True)
    for hand in hands.values():
        for path in hand["colliders"]:
            collision = PhysxSchema.PhysxCollisionAPI.Apply(stage.GetPrimAtPath(path))
            collision.CreateContactOffsetAttr(0.0001)
            collision.CreateRestOffsetAttr(0.0)
        for path, _ in hand["thumbs"]:
            UsdPhysics.MeshCollisionAPI.Apply(stage.GetPrimAtPath(path)).CreateApproximationAttr("convexHull")
        for path in hand["palms"]:
            prim = stage.GetPrimAtPath(path)
            UsdPhysics.MeshCollisionAPI.Apply(prim).CreateApproximationAttr("convexDecomposition")
            fit = PhysxSchema.PhysxConvexDecompositionCollisionAPI.Apply(prim)
            fit.CreateShrinkWrapAttr(True)
            fit.CreateMinThicknessAttr(0.0001)
            fit.CreateErrorPercentageAttr(0.01)
            fit.CreateVoxelResolutionAttr(8000000)
            fit.CreateMaxConvexHullsAttr(32)
            fit.CreateHullVertexLimitAttr(128)
    for path in explicit_hulls:
        prim = stage.GetPrimAtPath(path)
        UsdPhysics.CollisionAPI.Apply(prim).CreateCollisionEnabledAttr(True)
        UsdPhysics.MeshCollisionAPI.Apply(prim).CreateApproximationAttr("convexHull")
        PhysxSchema.PhysxConvexHullCollisionAPI.Apply(prim).CreateHullVertexLimitAttr(255)
        contact = PhysxSchema.PhysxCollisionAPI.Apply(prim)
        contact.CreateContactOffsetAttr(0.0001)
        contact.CreateRestOffsetAttr(0.0)
        prim.CreateAttribute("newton:maxHullVertices", Sdf.ValueTypeNames.Int, custom=True).Set(-1)
    return verify_collision_settings(
        stage, robot_prim_path, expected_explicit_hulls=expected_explicit_hulls
    )


def verify_collision_settings(stage, robot_prim_path=None, expected_explicit_hulls=None):
    """Check settings, including after reopening an exported USD; raise on mismatch."""
    hands, articulations = _collect(stage, robot_prim_path)
    explicit_hulls, explicit_articulations = _collect_explicit_hulls(
        stage, robot_prim_path, expected_count=expected_explicit_hulls
    )

    def check(path, name, expected):
        actual = stage.GetPrimAtPath(path).GetAttribute(name).Get()
        matches = (
            isinstance(actual, (int, float)) and math.isclose(actual, expected, rel_tol=1e-6, abs_tol=1e-10)
            if isinstance(expected, float)
            else actual == expected
        )
        if not matches:
            raise RuntimeError(f"{path}: {name} = {actual!r}; expected {expected!r}")

    for path in articulations | explicit_articulations:
        check(path, "physxArticulation:enabledSelfCollisions", True)
    for hand in hands.values():
        for path in hand["colliders"]:
            check(path, "physxCollision:contactOffset", 0.0001)
            check(path, "physxCollision:restOffset", 0.0)
        for path, _ in hand["thumbs"]:
            check(path, "physics:approximation", "convexHull")
        for path in hand["palms"]:
            check(path, "physics:approximation", "convexDecomposition")
            for name, expected in _PALM_ATTRIBUTES.items():
                check(path, f"physxConvexDecompositionCollision:{name}", expected)
    for path in explicit_hulls:
        check(path, "physics:collisionEnabled", True)
        check(path, "physics:approximation", "convexHull")
        check(path, "physxConvexHullCollision:hullVertexLimit", 255)
        check(path, "physxCollision:contactOffset", 0.0001)
        check(path, "physxCollision:restOffset", 0.0)
        check(path, "newton:maxHullVertices", -1)
    return _summary(hands, explicit_hulls)
