# revo3_system

> **Default MJCF and USD must be generated locally since 20261025.**
> This repository ships URDF, assets, and conversion tools. From the repository root, run
> `./convert_all_urdf_to_mjcf.sh` (default: URDF inertia) or
> `./convert_all_urdf_to_usd.sh` (default: flattened USD, requires Isaac Lab / Isaac Sim).
> See [conversion setup](../CONVERSION.md).

`revo3_system` contains standalone **BrainCo Revo3** dexterous hand assets, organized into two parallel, fully self-contained sub-packages by degree-of-freedom configuration:

- [`revo3_21dof/`](revo3_21dof/README.md): **21-DoF** left and right hands in Basic, Touch ML, and Touch MX variants, plus a reviewed right-hand collision snapshot.
- [`revo3_13dof/`](revo3_13dof/README.md): **13-DoF** (`DBL1` / `DBR1`, `V0W0_V100`) left and right hands with 139 pre-decomposed convex hulls per hand.

## Version Comparison

| Preview | Package | Active DoF | Finger Structure | Tactile Variants | Canonical URDFs | Collision Geometry | MJCF and USD |
| --- | --- | ---: | --- | --- | --- | --- | --- |
| <img src="../visualizations/revo3_system/urdf/BC_Revo3_URDF_UBL1_V0W0_V100.png" alt="Revo3 21-DoF Basic left hand (UBL1)" width="88"><br><img src="../visualizations/revo3_system/urdf/BC_Revo3_URDF_UBR1_V0W0_V100.png" alt="Revo3 21-DoF Basic right hand (UBR1)" width="88"> | [`revo3_21dof/`](revo3_21dof/README.md) | **21** | Thumb 5 DoF (`CMP/CMR/MCP/PIP/DIP`) + 4 fingers × 4 DoF (`MPR/MCP/PIP/DIP`) | Basic, Touch ML, Touch MX | [6 URDFs by SKU](revo3_21dof/README.md#model-files) | Backtrim palm + 32 thumb CMR hulls (`v4`) | [Reviewed right snapshot](revo3_21dof/optimized/right_20261027/README.md) (144 hulls, MJCF + USD) |
| <img src="../visualizations/revo3_system/urdf/BC_Revo3_URDF_DBL1_V0W0_V100.png" alt="Revo3 13-DoF left hand (DBL1)" width="88"><br><img src="../visualizations/revo3_system/urdf/BC_Revo3_URDF_DBR1_V0W0_V100.png" alt="Revo3 13-DoF right hand (DBR1)" width="88"> | [`revo3_13dof/`](revo3_13dof/README.md) | **13** | Thumb 4 DoF (`CMC/CMR/MCP/DIP`) + Index 3 DoF (`MPR/MCP/DIP`) + Middle/Ring/Little × 2 DoF (`MCP/DIP`) | Base (non-tactile) | 2 ([DBL1](revo3_13dof/urdf/BC_Revo3_URDF_DBL1_V0W0_V100.urdf), [DBR1](revo3_13dof/urdf/BC_Revo3_URDF_DBR1_V0W0_V100.urdf)) | Explicit v7 merged-solid convex hulls (**139 hulls/hand**, ≤ 40 verts/hull, 0 initial self-contacts) | [Generate locally](../CONVERSION.md) |

## Directory Layout

```text
revo3_system/
├── README.md
├── revo3_21dof/                        # Revo3 21-DoF left & right hands
│   ├── README.md
│   ├── meshes/hands/{visual,collision}/
│   ├── optimized/right_20261027/       # Reviewed 21-DoF right-hand MJCF/USD snapshot
│   ├── tools/                          # Appearance generation utility
│   ├── urdf/                           # 6 canonical URDFs (Basic / Touch ML / Touch MX × left / right)
│   └── validation/                     # Joint-limit validation records
└── revo3_13dof/                        # Revo3 13-DoF (DBL1 / DBR1) left & right hands
    ├── README.md
    ├── meshes/hands/{visual,collision}/
    ├── urdf/                           # 2 canonical URDFs (BC_Revo3_URDF_{DBL1,DBR1}_V0W0_V100.urdf)
    └── validation/                     # v7 collision audit JSONs & verify_assets.py
```

Each sub-package is fully self-contained: all URDFs resolve their meshes via relative paths (`../meshes/hands/...`), with no ROS package resolution required.

## Quick Start

Run from the repository root:

```bash
# 1. Generate local MJCF and/or USD for all models (including both revo3_21dof and revo3_13dof)
./convert_all_urdf_to_mjcf.sh
./convert_all_urdf_to_usd.sh            # requires Isaac Lab / Isaac Sim

# 2. Verify asset integrity (Python 3.10+ standard library; add --runtime for MuJoCo / OpenUSD checks)
python3 revo3_system/revo3_21dof/optimized/right_20261027/verify_assets.py
python3 revo3_system/revo3_13dof/validation/verify_assets.py
```

## Path Migration Note

The standalone 21-DoF URDFs now live in `revo3_system/revo3_21dof/urdf/`.
Use the [model table](revo3_21dof/README.md#model-files) to select the new filename for each hand.
Update any paths to generated MJCF and USD files to use the same filename stem.

- `revo3_system/optimized/right_20261027/` -> `revo3_system/revo3_21dof/optimized/right_20261027/`
- `revo3_system/meshes/hands/` -> `revo3_system/revo3_21dof/meshes/hands/`
