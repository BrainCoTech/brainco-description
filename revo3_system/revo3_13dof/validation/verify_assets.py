#!/usr/bin/env python3
"""Check the Revo3 13-DoF (DBL1 / DBR1) URDFs, meshes, and collision reports.

Run from any directory (no external dependencies required for default mode):
    python3 revo3_system/revo3_13dof/validation/verify_assets.py

Add --runtime to also verify MuJoCo loading (and USD if present or via --usd):
    python3 revo3_system/revo3_13dof/validation/verify_assets.py --runtime
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import xml.etree.ElementTree as ET
from pathlib import Path


SKU_BY_SIDE = {"left": "DBL1", "right": "DBR1"}

EXPECTED_JOINTS = {
    "left": [
        "left_thumb_CMC_joint",
        "left_thumb_CMR_joint",
        "left_thumb_MCP_joint",
        "left_thumb_DIP_joint",
        "left_index_MPR_joint",
        "left_index_MCP_joint",
        "left_index_DIP_joint",
        "left_middle_MCP_joint",
        "left_middle_DIP_joint",
        "left_ring_MCP_joint",
        "left_ring_DIP_joint",
        "left_little_MCP_joint",
        "left_little_DIP_joint",
    ],
    "right": [
        "right_thumb_CMC_joint",
        "right_thumb_CMR_joint",
        "right_thumb_MCP_joint",
        "right_thumb_DIP_joint",
        "right_index_MPR_joint",
        "right_index_MCP_joint",
        "right_index_DIP_joint",
        "right_middle_MCP_joint",
        "right_middle_DIP_joint",
        "right_ring_MCP_joint",
        "right_ring_DIP_joint",
        "right_little_MCP_joint",
        "right_little_DIP_joint",
    ],
}

HULL_NAME_RE = re.compile(r".*_hull_\d{3}$")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def model_stem(side: str) -> str:
    return f"BC_Revo3_URDF_{SKU_BY_SIDE[side]}_V0W0_V100"


def check_urdf(root_dir: Path, side: str) -> tuple[set[Path], set[Path]]:
    urdf_path = root_dir / "urdf" / f"{model_stem(side)}.urdf"
    require(urdf_path.is_file(), f"Missing URDF: {urdf_path}")
    raw = urdf_path.read_text(encoding="utf-8")
    require("_plam_" not in raw, f"Legacy typo '_plam_' found in {urdf_path.name}")

    tree = ET.parse(urdf_path)
    robot = tree.getroot()
    require(robot.get("name") == urdf_path.stem, f"Unexpected robot name: {robot.get('name')}")

    rev_joints = [j.get("name") for j in robot.findall("joint") if j.get("type") == "revolute"]
    require(rev_joints == EXPECTED_JOINTS[side], f"{side} revolute joints mismatch: {rev_joints}")

    for j in robot.findall("joint"):
        if j.get("type") == "fixed":
            for forbidden in ("axis", "limit", "mimic"):
                require(j.find(forbidden) is None, f"Fixed joint {j.get('name')} has <{forbidden}>")

    visuals = robot.findall(".//visual")
    collisions = robot.findall(".//collision")
    require(len(visuals) == 30, f"{side} visual count = {len(visuals)}, expected 30")
    require(len(collisions) == 139, f"{side} collision count = {len(collisions)}, expected 139")

    seen_col_names = set()
    unique_col_meshes = set()
    for col in collisions:
        cname = col.get("name") or ""
        require(bool(HULL_NAME_RE.fullmatch(cname)), f"Non-standard collision name: {cname}")
        require(cname not in seen_col_names, f"Duplicate collision name: {cname}")
        seen_col_names.add(cname)
        mesh = col.find("geometry/mesh")
        require(mesh is not None and mesh.get("filename"), f"Missing collision mesh on {cname}")
        resolved = (urdf_path.parent / mesh.get("filename")).resolve()
        require(resolved.is_relative_to(root_dir / "meshes/hands/collision") and resolved.suffix == ".obj",
                f"Invalid collision mesh: {resolved}")
        require(resolved.is_file(), f"Missing collision mesh: {resolved}")
        require(bool(HULL_NAME_RE.fullmatch(resolved.stem)), f"Collision file not a hull: {resolved.name}")
        unique_col_meshes.add(resolved)

    unique_visual_meshes = set()
    for vis in visuals:
        mesh = vis.find("geometry/mesh")
        require(mesh is not None and mesh.get("filename"), "Missing visual mesh")
        resolved = (urdf_path.parent / mesh.get("filename")).resolve()
        require(resolved.is_relative_to(root_dir / "meshes/hands/visual") and resolved.suffix.lower() == ".stl",
                f"Invalid visual mesh: {resolved}")
        require(resolved.is_file(), f"Missing visual mesh: {resolved}")
        unique_visual_meshes.add(resolved)

    report_path = root_dir / "validation" / f"collision_validation_{side}_v7.json"
    report = json.loads(report_path.read_text(encoding="utf-8"))
    require(report["sku"] == SKU_BY_SIDE[side], f"Wrong SKU in {report_path.name}")
    require(report["urdf_name"] == robot.get("name"), f"Wrong model in {report_path.name}")
    require(report["inventory"]["hulls_per_hand"] == len(collisions), f"Incorrect hull count for {side}")
    require(report["inventory"]["unique_hulls_in_sku"] == len(unique_col_meshes),
            f"Incorrect unique hull count for {side}")

    # Derive the expected file set from the URDF, independently of the report.
    manifests = {path.parent / "SOURCE.json" for path in unique_col_meshes}
    files = {urdf_path} | unique_visual_meshes | unique_col_meshes | manifests
    hashes = report["sha256"]
    require(set(hashes) == {p.relative_to(root_dir).as_posix() for p in files},
            f"File list mismatch in {report_path.name}")
    for path in sorted(files):
        rel = path.relative_to(root_dir).as_posix()
        require(hashlib.sha256(path.read_bytes()).hexdigest() == hashes[rel], f"Checksum mismatch: {rel}")

    return unique_visual_meshes, unique_col_meshes


def check_runtime(root_dir: Path, usd_paths: list[Path]) -> None:
    import mujoco as mj

    def check_model(model: mj.MjModel, name: str, side: str) -> None:
        joints = [model.joint(i).name for i in range(model.njnt)]
        require(joints == EXPECTED_JOINTS[side], f"{name}: unexpected joints: {joints}")
        count = sum(bool(model.geom_contype[i] or model.geom_conaffinity[i]) for i in range(model.ngeom))
        require(count == 139, f"{name}: expected 139 collision geoms, found {count}")
        data = mj.MjData(model)
        mj.mj_forward(model, data)
        require(data.ncon == 0, f"{name}: {data.ncon} initial self-contacts")

    for side in EXPECTED_JOINTS:
        urdf = root_dir / "urdf" / f"{model_stem(side)}.urdf"
        # MuJoCo strips URDF mesh directories by default. Preserve them in memory.
        robot = ET.parse(urdf).getroot()
        extension = ET.SubElement(robot, "mujoco")
        ET.SubElement(extension, "compiler", strippath="false", meshdir=urdf.parent.as_posix() + "/")
        check_model(mj.MjModel.from_xml_string(ET.tostring(robot, encoding="unicode")), urdf.name, side)

        mjcf = root_dir / "mjcf" / f"{urdf.stem}.xml"
        if mjcf.is_file():
            check_model(mj.MjModel.from_xml_path(str(mjcf)), mjcf.name, side)

    if usd_paths:
        from pxr import Usd, UsdGeom, UsdPhysics

        for usd_path in usd_paths:
            require(usd_path.is_file(), f"USD not found: {usd_path}")
            stage = Usd.Stage.Open(str(usd_path))
            joints = [p.GetName() for p in stage.Traverse() if p.IsA(UsdPhysics.RevoluteJoint)]
            require(len(joints) == 13, f"{usd_path.name}: expected 13 revolute joints, found {len(joints)}")
            colliders = [
                p for p in stage.Traverse()
                if p.IsA(UsdGeom.Mesh)
                and p.HasAPI(UsdPhysics.CollisionAPI)
                and UsdPhysics.CollisionAPI(p).GetCollisionEnabledAttr().Get()
            ]
            require(len(colliders) == 139, f"{usd_path.name}: expected 139 colliders, found {len(colliders)}")
            for prim in colliders:
                approx = UsdPhysics.MeshCollisionAPI(prim).GetApproximationAttr().Get()
                require(approx == "convexHull", f"{usd_path.name}: {prim.GetPath()} approx={approx!r}")
                require(prim.GetAttribute("newton:maxHullVertices").Get() == -1,
                        f"{usd_path.name}: {prim.GetPath()} missing newton:maxHullVertices=-1")
                require(prim.GetAttribute("physxConvexHullCollision:hullVertexLimit").Get() == 255,
                        f"{usd_path.name}: {prim.GetPath()} missing hullVertexLimit=255")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runtime", action="store_true", help="Load URDFs in MuJoCo and check any generated MJCF and USD files")
    parser.add_argument("--usd", type=Path, nargs="*", default=[], help="Optional USD paths to verify with --runtime")
    args = parser.parse_args()

    root_dir = Path(__file__).resolve().parents[1]
    visuals, hulls = set(), set()
    for side in EXPECTED_JOINTS:
        side_visuals, side_hulls = check_urdf(root_dir, side)
        visuals.update(side_visuals)
        hulls.update(side_hulls)

    require(len(visuals) == 25, f"Expected 25 unique visual STLs, found {len(visuals)}")
    require(len(hulls) == 180, f"Expected 180 unique collision OBJs, found {len(hulls)}")
    print(f"PASS: Both Revo3 13-DoF URDFs, {len(visuals)} visual STLs, "
          f"{len(hulls)} unique convex hulls (139 per hand), and asset checksums verified.")

    if args.runtime:
        usd_targets = list(args.usd)
        if not usd_targets:
            for side in EXPECTED_JOINTS:
                cand = root_dir / "usd" / f"{model_stem(side)}.usd"
                if cand.is_file():
                    usd_targets.append(cand)
        check_runtime(root_dir, usd_targets)
        usd_msg = f" + {len(usd_targets)} USD(s)" if usd_targets else ""
        print(f"PASS: MuJoCo verified 13 joints and zero initial self-contacts per hand{usd_msg}.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
