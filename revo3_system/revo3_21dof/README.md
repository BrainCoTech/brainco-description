# revo3_21dof

> **Default MJCF and USD must be generated locally since 20261025.**
> This repository ships URDF, assets, and conversion tools. From the repository root, run
> `./convert_all_urdf_to_mjcf.sh` (default: URDF inertia) or
> `./convert_all_urdf_to_usd.sh` (default: flattened USD, requires Isaac Lab / Isaac Sim).
> See [conversion setup](../../CONVERSION.md).

Navigation: [Repository README](../../README.md) · [`revo3_system` overview](../README.md) · Sibling package: [`revo3_13dof`](../revo3_13dof/README.md)

The **Revo3 21-DoF** package includes left and right hands in three variants.
Basic has no tactile markers. Touch ML and Touch MX use different marker layouts.

## Model files

Each filename follows `BC_Revo3_URDF_<SKU>_<hardware>_<stage>.urdf`.
The URDF robot name and locally generated MJCF and USD files use the same stem.

| Variant | Hardware | Left hand | Right hand |
| --- | --- | --- | --- |
| Basic | `V0W0` | [`BC_Revo3_URDF_UBL1_V0W0_V100.urdf`](urdf/BC_Revo3_URDF_UBL1_V0W0_V100.urdf) | [`BC_Revo3_URDF_UBR1_V0W0_V100.urdf`](urdf/BC_Revo3_URDF_UBR1_V0W0_V100.urdf) |
| Touch ML | `V1W1` | [`BC_Revo3_URDF_UTL1_V1W1_V100.urdf`](urdf/BC_Revo3_URDF_UTL1_V1W1_V100.urdf) | [`BC_Revo3_URDF_UTR1_V1W1_V100.urdf`](urdf/BC_Revo3_URDF_UTR1_V1W1_V100.urdf) |
| Touch MX | `V2W2` | [`BC_Revo3_URDF_UTL2_V2W2_V100.urdf`](urdf/BC_Revo3_URDF_UTL2_V2W2_V100.urdf) | [`BC_Revo3_URDF_UTR2_V2W2_V100.urdf`](urdf/BC_Revo3_URDF_UTR2_V2W2_V100.urdf) |

When migrating from the previous standalone filenames, use Basic for unsuffixed files,
Touch ML for `_mt_touch`, and Touch MX for `_mx_touch`. The rename preserves all link names,
joint names, and tactile marker positions.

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
├── urdf/                               # Six standalone hand models listed above
└── validation/
    ├── right_joint_limits_20261104.json
    └── right_joint_limits_20261107.json
```

The URDFs use relative mesh paths (`../meshes/...`). Keep the `urdf/` and `meshes/`
directories together when copying the package. All three variants share the same physical geometry.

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
