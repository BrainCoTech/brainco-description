# revo3_13dof

> **Default MJCF and USD must be generated locally since 20261025.**
> This repository ships URDF, assets, and conversion tools. From the repository root, run
> `./convert_all_urdf_to_mjcf.sh` (default: URDF inertia) or
> `./convert_all_urdf_to_usd.sh` (default: flattened USD, requires Isaac Lab / Isaac Sim).
> See [conversion setup](../../CONVERSION.md).

Navigation: [Repository README](../../README.md) · [`revo3_system` overview](../README.md) · Sibling package: [`revo3_21dof`](../revo3_21dof/README.md)

This package contains the **Revo3 13-DoF** left (`DBL1`) and right (`DBR1`) hands.
Each URDF includes nominal joint limits and inertial properties, visual meshes, and 139 convex collision hulls.

| Left Hand (`DBL1`, `V0W0_V100`) | Right Hand (`DBR1`, `V0W0_V100`) |
| :---: | :---: |
| <img src="../../visualizations/revo3_system/urdf/BC_Revo3_URDF_DBL1_V0W0_V100.png" alt="Revo3 13-DoF left hand (DBL1)" width="180"> | <img src="../../visualizations/revo3_system/urdf/BC_Revo3_URDF_DBR1_V0W0_V100.png" alt="Revo3 13-DoF right hand (DBR1)" width="180"> |
| [`urdf/BC_Revo3_URDF_DBL1_V0W0_V100.urdf`](urdf/BC_Revo3_URDF_DBL1_V0W0_V100.urdf) | [`urdf/BC_Revo3_URDF_DBR1_V0W0_V100.urdf`](urdf/BC_Revo3_URDF_DBR1_V0W0_V100.urdf) |

The URDF filename follows `BC_Revo3_URDF_<SKU>_<hardware>_<stage>.urdf`.
The robot name, preview image, and locally generated MJCF and USD files use the same stem.

## Directory Layout

```text
revo3_system/revo3_13dof/
├── README.md
├── meshes/
│   └── hands/
│       ├── visual/{left,right,shared}/     # 25 STL visual meshes (4-finger meshes shared)
│       └── collision/{left,right,shared}/  # 180 unique v7 convex hull OBJs (139 instances/hand)
├── urdf/
│   ├── BC_Revo3_URDF_DBL1_V0W0_V100.urdf   # Left hand, 13 active joints
│   └── BC_Revo3_URDF_DBR1_V0W0_V100.urdf   # Right hand, 13 active joints
└── validation/
    ├── collision_validation_left_v7.json   # Left-hand (DBL1) v7 collision accuracy & MuJoCo audit
    ├── collision_validation_right_v7.json  # Right-hand (DBR1) v7 collision accuracy & MuJoCo audit
    └── verify_assets.py                    # Integrity + optional MuJoCo/USD runtime check
```

URDFs reference meshes via relative paths (`../meshes/hands/...`), so this folder is
fully self-contained with no ROS package resolution required.

## Active Joints & Limits (13 DoF per Hand)

Each hand has **13 revolute joints** and **17 fixed joints** (including world base mount, fixed `middle/ring/little_MPR_joint`, palm/rubber/LED mounts; prefix `left_` or `right_`):

| Joint (`{side}_*`) | Range (deg) | Range (rad) | Nominal Effort (N·m) | Max Velocity (rad/s) |
| --- | ---: | ---: | ---: | ---: |
| `thumb_CMC_joint` | `0.0` to `110.0` | `0.000000` to `1.919862` | `1.4` | `11.52` |
| `thumb_CMR_joint` | `0.0` to `106.0` | `0.000000` to `1.850049` | `0.7` | `11.52` |
| `thumb_MCP_joint` | `0.0` to `81.0` | `0.000000` to `1.413717` | `0.7` | `11.52` |
| `thumb_DIP_joint` | `0.0` to `93.0` | `0.000000` to `1.623156` | `0.7` | `11.52` |
| `index_MPR_joint` | `-15.0` to `30.0` | `-0.261799` to `0.523599` | `0.7` | `11.52` |
| `index_MCP_joint` | `0.0` to `91.0` | `0.000000` to `1.588250` | `0.7` | `11.52` |
| `index_DIP_joint` | `0.0` to `94.0` | `0.000000` to `1.640609` | `0.7` | `11.52` |
| `middle_MCP_joint` | `0.0` to `91.0` | `0.000000` to `1.588250` | `0.7` | `11.52` |
| `middle_DIP_joint` | `0.0` to `94.0` | `0.000000` to `1.640609` | `0.7` | `11.52` |
| `ring_MCP_joint` | `0.0` to `91.0` | `0.000000` to `1.588250` | `0.7` | `11.52` |
| `ring_DIP_joint` | `0.0` to `94.0` | `0.000000` to `1.640609` | `0.7` | `11.52` |
| `little_MCP_joint` | `0.0` to `91.0` | `0.000000` to `1.588250` | `0.7` | `11.52` |
| `little_DIP_joint` | `0.0` to `94.0` | `0.000000` to `1.640609` | `0.7` | `11.52` |

## Collision Geometry (v7 Merged-Solid Convex Hulls)

| Metric | Left (`DBL1`) | Right (`DBR1`) |
| --- | ---: | ---: |
| Convex hull instances per hand | 139 | 139 |
| Unique collision OBJs per hand (180 across both hands) | 97 | 97 |
| Shared 4-finger collision instances per hand | 56 (14 unique OBJs) | 56 (14 unique OBJs) |
| Unique / expanded hull vertices per hand | 2,747 / 4,085 | 2,743 / 4,081 |
| Max vertices per hull | ≤ 40 | ≤ 40 |
| Palm shell Chamfer error (`palm_link`, 44 hulls) | 0.704 mm | 0.693 mm |
| Worst per-part bidirectional Chamfer error | ≤ 0.715 mm | ≤ 0.714 mm |
| Initial self-contacts (zero pose) | 0 | 0 |

All collision meshes use explicit pre-decomposed convex hulls (`*_hull_NNN.obj`), built from merged rigid+silicone SDF solids while retaining separate `*_link` and `*_rubber_link` collision geoms for tactile/friction assignment.

When converting to USD via `./convert_all_urdf_to_usd.sh`, `convert_urdf_v4.py` /
`revo3_collision_v4.py` automatically preserves each hull with:
- `physics:approximation = "convexHull"` (skips redundant VHACD)
- `physxConvexHullCollision:hullVertexLimit = 255`
- `physxCollision:contactOffset = 0.0001`, `restOffset = 0.0`
- `newton:maxHullVertices = -1`

## Quick Loading Examples

Run from the repository root:

```python
# 1. MuJoCo (nominal converted MJCF after running ./convert_all_urdf_to_mjcf.sh)
import mujoco

model = mujoco.MjModel.from_xml_path("revo3_system/revo3_13dof/mjcf/BC_Revo3_URDF_DBL1_V0W0_V100.xml")
data = mujoco.MjData(model)
mujoco.mj_forward(model, data)

# 2. Newton direct URDF loading
import newton

builder = newton.ModelBuilder()
builder.add_urdf(
    "revo3_system/revo3_13dof/urdf/BC_Revo3_URDF_DBL1_V0W0_V100.urdf",
    floating=False,
    parse_visuals_as_colliders=False,
)
```

## Verification

The static check verifies joint names, mesh references, hull counts, and SHA-256 checksums
for both hands. The collision reports include geometric error measurements and reference
contact tests for the v7 convex meshes. Their file paths are relative to this package.

The runtime check requires MuJoCo. It also checks any generated MJCF files and uses
OpenUSD (`pxr`) when USD files are present. Run from the repository root.

```bash
# Static integrity check (Python 3.10+ standard library only)
python3 revo3_system/revo3_13dof/validation/verify_assets.py

# Check the URDFs in MuJoCo and any locally generated MJCF and USD models
python3 revo3_system/revo3_13dof/validation/verify_assets.py --runtime
```
