# BrainCo Robot Description Assets

> **IMPORTANT — Local conversion required since 20261025.**
> **Generate MJCF and USD from the canonical URDFs locally.**
> The repository ships URDF, meshes/textures, and complete conversion tools.

After preparing the appropriate Python environment, run these commands from the repository root:

```bash
./convert_all_urdf_to_mjcf.sh   # default: --method urdf
./convert_all_urdf_to_usd.sh    # default: --flatten; requires Isaac Lab / Isaac Sim
```

No conversion arguments are needed. See [environment setup and conversion guide](CONVERSION.md)
before running the USD command. Generated outputs are ignored by Git.

This repository contains public robot description assets for BrainCo robot hands, arms, and combined arm-hand systems. The package is intended for simulation, visualization, integration testing, and downstream robotics research.

The repository includes **31 URDF descriptions**, their mesh/texture assets, and tools to generate MJCF and USD locally. See [Release Notes](RELEASE_NOTES.md) for version history and model validation status.

## What Is Included

| System | Description | Included in Git | Generated locally |
| --- | --- | --- | --- |
| [`revo2_system`](revo2_system/README.md) | Revo2 left and right dexterous hands | URDF + assets | MJCF, USD |
| [`revo3_system`](revo3_system/README.md) / [`revo3_21dof`](revo3_system/revo3_21dof/README.md) | Revo3 21-DoF hands (Basic, Touch ML, Touch MX) and a reviewed right-hand collision snapshot | URDF + assets + right snapshot | MJCF, USD |
| [`revo3_system`](revo3_system/README.md) / [`revo3_13dof`](revo3_system/revo3_13dof/README.md) | Revo3 13-DoF left and right dexterous hands (`DBL1` / `DBR1`, `V0W0_V100`) with 139 convex hulls per hand | URDF + assets | MJCF, USD |
| `revoarm_system` | Single-arm and bimanual RevoArm assemblies with Revo2 / Revo3 (21-DoF) hands | URDF + assets | MJCF, USD |
| `revotron_system` | Single-arm and bimanual RevoTron platform assemblies with Revo3 (21-DoF) hands | URDF + assets | MJCF, USD |

> **Directory layout note (`revo3_system`):** Standalone Revo3 hand models are organized into two parallel, self-contained folders — [`revo3_system/revo3_21dof/`](revo3_system/revo3_21dof/README.md) and [`revo3_system/revo3_13dof/`](revo3_system/revo3_13dof/README.md). See [`revo3_system/README.md`](revo3_system/README.md) for a side-by-side comparison.

## Visual Catalog

The rendered previews below correspond to the robot description entry points in this repository. `Arm: None` means the model is a standalone dexterous hand with no arm assembly.

- **Revo3 21-DoF** standalone hands use SKU-based filenames. The catalog shows Basic (`UBL1` / `UBR1`). See the [21-DoF model table](revo3_system/revo3_21dof/README.md#model-files) for Touch ML (`UTL1` / `UTR1`) and Touch MX (`UTL2` / `UTR2`).
- **RevoArm and RevoTron** assemblies retain their existing filenames, including the `_mt_touch` and `_mx_touch` suffixes.
- **Revo3 13-DoF** models (`revo3_system/revo3_13dof/`) provide standalone left (`DBL1`) and right (`DBR1`) hands with explicit v7 SDF-bounded convex hulls (139 hulls/hand).

The previews show the hands at zero joint angles. Generate MJCF and USD locally to create the paths listed below.

### Standalone Hands

| Preview | Description files | Arm | Hand | Configuration | Side |
| --- | --- | --- | --- | --- | --- |
| <img src="visualizations/revo2_system/urdf/revo2_left.png" alt="revo2_left" width="120"> | URDF: `revo2_system/urdf/revo2_left.urdf`<br>MJCF: `revo2_system/mjcf/revo2_left.xml`<br>USD: `revo2_system/usd/revo2_left.usd` | None | Revo2 | Single hand | Left |
| <img src="visualizations/revo2_system/urdf/revo2_right.png" alt="revo2_right" width="120"> | URDF: `revo2_system/urdf/revo2_right.urdf`<br>MJCF: `revo2_system/mjcf/revo2_right.xml`<br>USD: `revo2_system/usd/revo2_right.usd` | None | Revo2 | Single hand | Right |
| <img src="visualizations/revo3_system/urdf/BC_Revo3_URDF_UBL1_V0W0_V100.png" alt="Revo3 21-DoF Basic left hand (UBL1)" width="120"> | URDF: [`revo3_system/revo3_21dof/urdf/BC_Revo3_URDF_UBL1_V0W0_V100.urdf`](revo3_system/revo3_21dof/urdf/BC_Revo3_URDF_UBL1_V0W0_V100.urdf)<br>MJCF: `revo3_system/revo3_21dof/mjcf/BC_Revo3_URDF_UBL1_V0W0_V100.xml`<br>USD: `revo3_system/revo3_21dof/usd/BC_Revo3_URDF_UBL1_V0W0_V100.usd` | None | Revo3 (21-DoF, `UBL1`) | Basic | Left |
| <img src="visualizations/revo3_system/urdf/BC_Revo3_URDF_UBR1_V0W0_V100.png" alt="Revo3 21-DoF Basic right hand (UBR1)" width="120"> | URDF: [`revo3_system/revo3_21dof/urdf/BC_Revo3_URDF_UBR1_V0W0_V100.urdf`](revo3_system/revo3_21dof/urdf/BC_Revo3_URDF_UBR1_V0W0_V100.urdf)<br>MJCF: `revo3_system/revo3_21dof/mjcf/BC_Revo3_URDF_UBR1_V0W0_V100.xml`<br>USD: `revo3_system/revo3_21dof/usd/BC_Revo3_URDF_UBR1_V0W0_V100.usd` | None | Revo3 (21-DoF, `UBR1`) | Basic | Right |
| <img src="visualizations/revo3_system/urdf/BC_Revo3_URDF_DBL1_V0W0_V100.png" alt="Revo3 13-DoF left hand (DBL1)" width="120"> | URDF: [`revo3_system/revo3_13dof/urdf/BC_Revo3_URDF_DBL1_V0W0_V100.urdf`](revo3_system/revo3_13dof/urdf/BC_Revo3_URDF_DBL1_V0W0_V100.urdf)<br>MJCF: `revo3_system/revo3_13dof/mjcf/BC_Revo3_URDF_DBL1_V0W0_V100.xml`<br>USD: `revo3_system/revo3_13dof/usd/BC_Revo3_URDF_DBL1_V0W0_V100.usd` | None | Revo3 (13-DoF, `DBL1`) | Single hand | Left |
| <img src="visualizations/revo3_system/urdf/BC_Revo3_URDF_DBR1_V0W0_V100.png" alt="Revo3 13-DoF right hand (DBR1)" width="120"> | URDF: [`revo3_system/revo3_13dof/urdf/BC_Revo3_URDF_DBR1_V0W0_V100.urdf`](revo3_system/revo3_13dof/urdf/BC_Revo3_URDF_DBR1_V0W0_V100.urdf)<br>MJCF: `revo3_system/revo3_13dof/mjcf/BC_Revo3_URDF_DBR1_V0W0_V100.xml`<br>USD: `revo3_system/revo3_13dof/usd/BC_Revo3_URDF_DBR1_V0W0_V100.usd` | None | Revo3 (13-DoF, `DBR1`) | Single hand | Right |

### RevoArm Assemblies

| Preview | Description files | Arm | Hand | Configuration | Side |
| --- | --- | --- | --- | --- | --- |
| <img src="visualizations/revoarm_system/urdf/revoarm_single_left_revo2.png" alt="revoarm_single_left_revo2" width="120"> | URDF: `revoarm_system/urdf/revoarm_single_left_revo2.urdf`<br>MJCF: `revoarm_system/mjcf/revoarm_single_left_revo2.xml`<br>USD: `revoarm_system/usd/revoarm_single_left_revo2.usd` | RevoArm | Revo2 | Single arm | Left |
| <img src="visualizations/revoarm_system/urdf/revoarm_single_right_revo2.png" alt="revoarm_single_right_revo2" width="120"> | URDF: `revoarm_system/urdf/revoarm_single_right_revo2.urdf`<br>MJCF: `revoarm_system/mjcf/revoarm_single_right_revo2.xml`<br>USD: `revoarm_system/usd/revoarm_single_right_revo2.usd` | RevoArm | Revo2 | Single arm | Right |
| <img src="visualizations/revoarm_system/urdf/revoarm_bimanual_revo2.png" alt="revoarm_bimanual_revo2" width="120"> | URDF: `revoarm_system/urdf/revoarm_bimanual_revo2.urdf`<br>MJCF: `revoarm_system/mjcf/revoarm_bimanual_revo2.xml`<br>USD: `revoarm_system/usd/revoarm_bimanual_revo2.usd` | RevoArm | Revo2 | Bimanual | Left + right |
| <img src="visualizations/revoarm_system/urdf/revoarm_single_left_revo3.png" alt="revoarm_single_left_revo3" width="120"> | URDF: `revoarm_system/urdf/revoarm_single_left_revo3.urdf`<br>MJCF: `revoarm_system/mjcf/revoarm_single_left_revo3.xml`<br>USD: `revoarm_system/usd/revoarm_single_left_revo3.usd` | RevoArm | Revo3 (21-DoF) | Single arm | Left |
| <img src="visualizations/revoarm_system/urdf/revoarm_single_right_revo3.png" alt="revoarm_single_right_revo3" width="120"> | URDF: `revoarm_system/urdf/revoarm_single_right_revo3.urdf`<br>MJCF: `revoarm_system/mjcf/revoarm_single_right_revo3.xml`<br>USD: `revoarm_system/usd/revoarm_single_right_revo3.usd` | RevoArm | Revo3 (21-DoF) | Single arm | Right |
| <img src="visualizations/revoarm_system/urdf/revoarm_bimanual_revo3.png" alt="revoarm_bimanual_revo3" width="120"> | URDF: `revoarm_system/urdf/revoarm_bimanual_revo3.urdf`<br>MJCF: `revoarm_system/mjcf/revoarm_bimanual_revo3.xml`<br>USD: `revoarm_system/usd/revoarm_bimanual_revo3.usd` | RevoArm | Revo3 (21-DoF) | Bimanual | Left + right |

### RevoTron Assemblies

| Preview | Description files | Arm | Hand | Configuration | Side |
| --- | --- | --- | --- | --- | --- |
| <img src="visualizations/revotron_system/urdf/revotron_single_left_revo3.png" alt="revotron_single_left_revo3" width="120"> | URDF: `revotron_system/urdf/revotron_single_left_revo3.urdf`<br>MJCF: `revotron_system/mjcf/revotron_single_left_revo3.xml`<br>USD: `revotron_system/usd/revotron_single_left_revo3.usd` | RevoTron | Revo3 (21-DoF) | Single arm | Left |
| <img src="visualizations/revotron_system/urdf/revotron_single_right_revo3.png" alt="revotron_single_right_revo3" width="120"> | URDF: `revotron_system/urdf/revotron_single_right_revo3.urdf`<br>MJCF: `revotron_system/mjcf/revotron_single_right_revo3.xml`<br>USD: `revotron_system/usd/revotron_single_right_revo3.usd` | RevoTron | Revo3 (21-DoF) | Single arm | Right |
| <img src="visualizations/revotron_system/urdf/revotron_bimanual_revo3.png" alt="revotron_bimanual_revo3" width="120"> | URDF: `revotron_system/urdf/revotron_bimanual_revo3.urdf`<br>MJCF: `revotron_system/mjcf/revotron_bimanual_revo3.xml`<br>USD: `revotron_system/usd/revotron_bimanual_revo3.usd` | RevoTron | Revo3 (21-DoF) | Bimanual | Left + right |

## Using the Models

Clone the repository, then generate the simulation format you need. Git LFS is
not required for the current release; older tags still contain historical
LFS-tracked USD files.

```bash
git clone https://github.com/BrainCoTech/brainco-description.git
cd brainco-description

# Python 3.10+; generation uses only the Python standard library.
./convert_all_urdf_to_mjcf.sh

# Activate your configured Isaac Lab / Isaac Sim environment first.
./convert_all_urdf_to_usd.sh
```

The tested USD environment is Isaac Sim 5.1.0 with Isaac Lab 2.3.2 and Python
3.11 on Ubuntu 22.04. Setup instructions and optional interpreter overrides are
in [CONVERSION.md](CONVERSION.md). Neither converter requires ROS or robot drivers.

URDF and the generated MJCF/USD models retain the complete visual appearance.

URDF files can be loaded by common robotics tools such as ROS, RViz, Pinocchio, Newton, and other URDF-compatible parsers.

After MJCF generation, the files can be loaded with MuJoCo:

```python
import mujoco

# Standalone Revo3 13-DoF (or 21-DoF: revo3_system/revo3_21dof/mjcf/BC_Revo3_URDF_UBL1_V0W0_V100.xml)
model = mujoco.MjModel.from_xml_path(
    "revo3_system/revo3_13dof/mjcf/BC_Revo3_URDF_DBL1_V0W0_V100.xml"
)
data = mujoco.MjData(model)

# Bimanual RevoArm assembly
arm_model = mujoco.MjModel.from_xml_path(
    "revoarm_system/mjcf/revoarm_bimanual_revo3.xml"
)
```

After USD generation, the files can be opened with USD-compatible tools such as `usdview` or loaded in NVIDIA Isaac Sim / Isaac Lab:

```bash
usdview revo3_system/revo3_21dof/usd/BC_Revo3_URDF_UBL1_V0W0_V100.usd
usdview revo3_system/revo3_13dof/usd/BC_Revo3_URDF_DBL1_V0W0_V100.usd
```

The generated USD files are flattened entry points. They do not require
generated configuration USD layers, but textured visuals (such as the Revo3
21-DoF palm screen) still reference images under their sub-package's `meshes/`
directory. Preserve those relative paths.

Mesh paths are stored as relative paths, so load models from the repository root or preserve the sub-package directory layout when copying files into another project.

## Notes For Simulation

- MJCF files separate visual (group `2`) and collision (group `3`) geometry where applicable. Visual geoms are intended for rendering, while collision geoms are intended for contact simulation.
- USD files include the converted robot hierarchy, visual and collision geometry, PhysX articulation metadata, and Isaac robot/link/joint metadata where applicable. For Revo3 13-DoF, the 139 pre-decomposed convex hulls per hand are preserved directly as `convexHull` without re-running VHACD.
- Canonical URDFs are provided as nominal description assets; controller gains, task-space policies, and application-specific simulation settings remain under downstream project control.
- The [reviewed Revo3 21-DoF right-hand snapshot](revo3_system/revo3_21dof/optimized/right_20261027/README.md) includes ready-to-load MJCF and USD files.

## Work In Progress

The public asset set is still evolving. Planned or ongoing work includes:

- MJCF actuator definitions and control-ready simulation settings.
- Additional validation across common robotics and simulation toolchains.

## License

This repository is licensed under the [Apache License 2.0](LICENSE), unless otherwise noted in individual files (for example, `convert_urdf_new.py` retains its original BSD-3-Clause license header from Isaac Lab).
