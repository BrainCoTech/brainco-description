# revo3_21dof

> **Default MJCF and USD must be generated locally since 20261025.**
> This repository ships URDF, assets, and conversion tools. From the repository root, run
> `./convert_all_urdf_to_mjcf.sh` (default: URDF inertia) or
> `./convert_all_urdf_to_usd.sh` (default: flattened USD, requires Isaac Lab / Isaac Sim).
> See [conversion setup](../../CONVERSION.md).

Navigation: [Repository README](../../README.md) · [`revo3_system` overview](../README.md) · Sibling package: [`revo3_13dof`](../revo3_13dof/README.md)

Self-contained **Revo3 21-DoF** left & right dexterous hand URDF + mesh bundle (base / MX / MT tactile variants).

An optional [reviewed right-hand collision snapshot (2026-10-27)](optimized/right_20261027/README.md)
is provided separately with ready-to-load MJCF/USD, 144 convex instances and 90 unique meshes.
This snapshot preserves the original visuals and includes integrity checks and validation notes.
It does not change the canonical URDFs or the default conversion workflow.

## Directory Layout

```text
revo3_system/revo3_21dof/
├── README.md
├── meshes/
│   └── hands/{visual,collision}/
├── optimized/
│   └── right_20261027/                 # Reviewed right-hand MJCF/USD convex snapshot
├── tools/
│   └── build_left_appearance.py
├── urdf/
│   ├── revo3_left.urdf                 # Left hand, no tactile markers
│   ├── revo3_left_mx_touch.urdf        # Left hand, MX tactile markers
│   ├── revo3_left_mt_touch.urdf        # Left hand, MT tactile markers
│   ├── revo3_right.urdf                # Right hand, no tactile markers
│   ├── revo3_right_mx_touch.urdf       # Right hand, MX tactile markers
│   └── revo3_right_mt_touch.urdf       # Right hand, MT tactile markers
└── validation/
    ├── right_joint_limits_20261104.json
    └── right_joint_limits_20261107.json
```

URDFs reference meshes via relative paths (`../meshes/...`), so this folder is
fully self-contained — no ROS package resolution required.
Unsuffixed URDFs have no tactile markers; `*_mx_touch.urdf` selects MX and
`*_mt_touch.urdf` selects MT. All three variants share the same physical geometry.
RViz / MoveIt / urdfpy / PyBullet / Pinocchio all resolve relative
`<mesh filename>` against the URDF file's directory.

## Active Joints (21 DoF per Hand)

Each hand has 21 revolute joints (prefix `left_` or `right_`):

- **Thumb (5 DoF)**: `thumb_CMP_joint`, `thumb_CMR_joint`, `thumb_MCP_joint`, `thumb_PIP_joint`, `thumb_DIP_joint`
- **Index / Middle / Ring / Little (4 × 4 DoF)**: `{finger}_MPR_joint`, `{finger}_MCP_joint`, `{finger}_PIP_joint`, `{finger}_DIP_joint`

## Joint Bounds & Validation

Right-hand joint bounds were updated on 2026-11-07 from the user-defined spreadsheet,
with 11 joint ranges changed and thumb CMR retained at 0–106 degrees. Joint zeros, origins,
axes and encoder biases are unchanged. The full 21-joint ranges are recorded in
[the snapshot manifest](optimized/right_20261027/collision_manifest.json) under
`physics.joint_limits_rad`. Historical validation reports retain their original ranges;
see [the current limit checks](validation/right_joint_limits_20261107.json).

To verify the reviewed right-hand snapshot from the repository root:

```bash
python3 revo3_system/revo3_21dof/optimized/right_20261027/verify_assets.py
python3 revo3_system/revo3_21dof/optimized/right_20261027/verify_assets.py --runtime
```
