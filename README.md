# RoCo Dataset Devkit

Dataset loading, inspection, conversion, generation, and preview tools for RoCo robotic assembly demonstrations.

RoCo covers simulated and physical gearbox and industrial board assembly across Galaxea R1, R1 Lite, R1 Pro, and PiPER robots. The release includes HDF5 and LeRobot subsets; see the [release inventory](docs/release_inventory.md) for the task, robot, counts, and formats.

This repository is scoped as a dataset/devkit package. It is intended for users who want to read RoCo HDF5 episodes, convert raw exports into a stable public schema, inspect dataset metadata, create quick visual previews without launching Isaac Sim, or collect additional simulator episodes with the included rule-based automation scripts.

For the benchmark environments, generation code, and simulator setup, see the scene repositories:

```text
https://github.com/rocochallenge/gearboxAssembly
https://github.com/rocochallenge/taskBoardAssembly
```

The original RoCo Challenge page is available at [RoCo Challenge@AAAI 2026](https://rocochallenge.github.io/RoCo2026/doc.html).

## What This Repository Provides

- HDF5 data-loading utilities in `data_loader/` that work without Isaac Lab or Isaac Sim.
- A normalized episode interface for raw HDF5 files and devkit-standard HDF5 episodes.
- CLI examples for loading, exporting, inspecting, and previewing episode files.
- Documentation for the standard dataset schema and simulation data generation entry point.
- The included gearbox generator supports R1 and R1 Lite. PiPER generation is maintained in the scene repositories; see [generation instructions](docs/data_generation.md).
- Automatic rule-based data collection scripts that can keep generating high-quality additional episodes beyond the public dataset release.
- Python package metadata so the devkit can be installed in editable mode and used through `roco-*` commands.

## Repository Layout

```text
roco_dataset_devkit/
|-- README.md
|-- data_loader/
|   |-- __init__.py
|   |-- common.py
|   `-- hdf5_dataset.py
|-- docs/
|   |-- data_format.md
|   |-- data_generation.md
|   |-- webpage_assets.md
|   `-- images/
|-- examples/
|   `-- load_dataset.py
|-- scripts/
|   |-- download_dataset.py
|   |-- export_episode.py
|   `-- generate_dataset.py
|-- tools/
|   |-- inspect_dataset.py
|   `-- review_hdf5.py
`-- visualization/
    `-- preview_episode.py
```

`data_loader/` intentionally lives at the repository root. It is the public dataset/devkit layer and should stay importable without Isaac Lab or Isaac Sim.

## Installation

Dataset-only utilities require `numpy` and `h5py`.

Install the devkit in editable mode:

```bash
python -m pip install -e .
```

Install the download extra when fetching the official dataset from Hugging Face:

```bash
python -m pip install -e ".[download]"
```

Install optional extras when image preview, interactive HDF5 playback, or simulation-generation helpers are needed:

```bash
python -m pip install -e ".[visualization,generation]"
```

The editable install provides these command-line entry points:

```text
roco-load-dataset
roco-download-dataset
roco-export-episode
roco-inspect-dataset
roco-review-hdf5
roco-preview-episode
roco-generate-dataset
```

## Dataset Download

The paper reports the following demonstration counts. Select a count to open
the corresponding Hugging Face dataset or directory; a dash means no subset
is listed in the paper.

| Robot | Gearbox simulation: assembly | Physical gearbox: T1 | Physical gearbox: T3 | Board simulation: assembly | Physical board: assembly |
| --- | --- | --- | --- | --- | --- |
| Galaxea R1 | [191](https://huggingface.co/datasets/sgeaichallenge/rocochallenge2025/tree/main/gearbox_assembly_demos_updated) | [216](https://huggingface.co/datasets/sgeaichallenge/rocochallenge2025/tree/main/gearbox_assembly_real_demos) | [220](https://huggingface.co/datasets/sgeaichallenge/rocochallenge2025/tree/main/gearbox_assembly_real_demos_task3) | — | — |
| Galaxea R1 Lite | [110](https://huggingface.co/datasets/sgeaichallenge/roco-gearbox-assembly-r1lite-r1pro/tree/main/lite) | [199](https://huggingface.co/datasets/sgeaichallenge/rocochallenge2025/tree/main/real_assembly_r1lite/h5/task1) | [199](https://huggingface.co/datasets/sgeaichallenge/rocochallenge2025/tree/main/real_assembly_r1lite/h5/task3) | [58](https://huggingface.co/datasets/sgeaichallenge/roco2-taskboard-assembly/tree/main/Lite/full_success) | [51](https://huggingface.co/datasets/sgeaichallenge/r1pro-gearbox-r1lite-taskboard/tree/main/datasets/r1lite/taskboard/scene_subset_h264_v1) |
| Galaxea R1 Pro | [103](https://huggingface.co/datasets/sgeaichallenge/roco-gearbox-assembly-r1lite-r1pro/tree/main/pro) | [120](https://huggingface.co/datasets/sgeaichallenge/r1pro-gearbox-r1lite-taskboard/tree/main/datasets/r1pro/gearbox_task1/lerobot) | [120](https://huggingface.co/datasets/sgeaichallenge/r1pro-gearbox-r1lite-taskboard/tree/main/datasets/r1pro/gearbox_task3/lerobot) | [50](https://huggingface.co/datasets/sgeaichallenge/roco2-taskboard-assembly/tree/main/Pro/full_success) | — |
| PiPER | [100](https://huggingface.co/datasets/sgeaichallenge/piper_gearbox_taskboard/tree/main/simulation_data/gearbox_task1) | [104](https://huggingface.co/datasets/sgeaichallenge/piper_gearbox_taskboard/tree/main/gearbox_task1) | [105](https://huggingface.co/datasets/sgeaichallenge/piper_gearbox_taskboard/tree/main/gearbox_task3) | [100](https://huggingface.co/datasets/sgeaichallenge/piper_gearbox_taskboard/tree/main/simulation_data/industrial_board) | [102](https://huggingface.co/datasets/sgeaichallenge/piper_gearbox_taskboard) |

The PiPER physical-board dataset is rooted at the linked repository's root.
Its task label describes gearbox assembly on the taskboard. The PiPER
repository is gated: sign in to Hugging Face and obtain access to read or
download its files. See the [release inventory](docs/release_inventory.md)
for formats, metadata, and separately stored partial-success subsets.

The data are hosted on Hugging Face and are not bundled with this repository.
The downloader's default is the legacy RoCo gearbox dataset:

```text
https://huggingface.co/datasets/rocochallenge2025/rocochallenge2025
```

The legacy dataset is large, so download it to external storage when needed.
Other subsets are hosted in the repositories linked above. To download one,
specify its repository and directory, for example:

```bash
roco-download-dataset --repo-id sgeaichallenge/roco2-taskboard-assembly \
  --output-dir data/taskboard --include 'Lite/full_success/**'
```

Legacy dataset parts:

- `real_assembly_r1lite`: real-robot data collected with R1 Lite.
- `gearbox_assembly_real_demos`: Task 1 real-robot demonstrations collected with R1.
- `gearbox_assembly_real_demos_task3`: Task 3 real-robot demonstrations collected with R1.
- `gearbox_assembly_demos_updated`: simulation data collected with R1 in the simulator.

Download the full dataset snapshot:

```bash
roco-download-dataset --output-dir data/rocochallenge2025
```

Download only selected file patterns:

```bash
roco-download-dataset \
  --output-dir data/rocochallenge2025 \
  --include "*.h5,*.hdf5"
```

Preview the download plan without fetching files:

```bash
roco-download-dataset --output-dir data/rocochallenge2025 --dry-run
```

## Dataset Loading

The loader supports the devkit-normalized schema and selected raw HDF5 layouts. It does not load LeRobot v2.1 or v3 datasets; use the corresponding LeRobot tooling for those subsets.

- **Normalized episodes**: root `/action`, `/observations/qpos`, `/observations/qvel`, and `/observations/images/<camera>`.
- **Raw HDF5 layouts**: split action fields such as `/actions/left_arm_action` and observation fields such as `/observations/head_rgb`, `/observations/left_arm_joint_pos`, and `/current_time`.

Inspect a dataset directory or one episode file:

```bash
python -m data_loader.hdf5_dataset data/rocochallenge2025 --recursive --no-images
```

Run the minimal loading example:

```bash
roco-load-dataset data/rocochallenge2025 --recursive --no-images
```

Load one episode in Python:

```python
from data_loader import RoCoDataset

dataset = RoCoDataset("data/rocochallenge2025", recursive=True, include_images=False)
episode = dataset[0]

print(episode["metadata"].source_format)
print(episode["observations"]["qpos"].shape)
print(episode["actions"].shape)
```

The returned episode dictionary has a stable structure:

```text
episode
|-- metadata
|-- observations
|   |-- images
|   |-- depth
|   |-- qpos
|   `-- qvel
|-- actions
`-- timestamp
```

Recommended local data organization after download:

```text
data/
`-- rocochallenge2025/
    |-- ...
    `-- episode files
```

Do not commit downloaded dataset files to this repository.

## Episode Export

Normalize raw HDF5 files into the public standard schema:

```bash
roco-export-episode \
  path/to/raw_episode.hdf5 \
  data/sim/episode_000000.hdf5 \
  --sim \
  --task Template-Galaxea-Lab-External-Direct-v0
```

Batch export a directory:

```bash
roco-export-episode \
  path/to/raw_episodes \
  data/sim_standard \
  --sim \
  --recursive
```

The exported standard schema uses `/action`, `/observations/qpos`, `/observations/qvel`, `/observations/images/<camera>`, optional `/observations/depth/<camera>`, and `/timestamp`.

## Automatic Data Generation

The bundled Isaac Lab generation entry point collects raw gearbox HDF5 episodes for the existing Galaxea workflows:

```bash
roco-generate-dataset \
  --task Template-Galaxea-Lab-External-Direct-v0 \
  --num-episodes 100 \
  --output-dir data/sim/raw_r1lite \
  --enable_cameras \
  --headless
```

Generation uses the active robot bundle in `Galaxea_Lab_External.robots.robot_bundles`. The bundled default is R1 Lite. The PiPER simulation generators are maintained in the scene repositories, not this bundled entry point. For the verified PiPER gearbox command, setup requirements, and the industrial board repository, see [data generation](docs/data_generation.md).

Large local collections can be produced by increasing `--num-episodes` and running multiple jobs as compute and storage allow. Convert generated raw files into the public schema with `roco-export-episode` before mixing them with downloaded release data.

## Inspection and Preview

Inspect metadata without loading image arrays:

```bash
roco-inspect-dataset data/sim/standard --episodes
```

Review the raw contents of one arbitrary HDF5 file:

```bash
roco-review-hdf5 path/to/episode.h5 --list-only
```

Interactively select a dataset path and preview camera/video datasets when visualization extras are installed:

```bash
roco-review-hdf5 path/to/episode.h5 --max-rows 300
```

Review one dataset path directly:

```bash
roco-review-hdf5 path/to/episode.h5 --dataset observations/head_rgb --max-rows 300
```

Save first-frame RGB previews when Pillow is installed:

```bash
roco-preview-episode data/sim/standard/episode_000000.hdf5 --output-dir previews
```

## Documentation

- [docs/data_format.md](docs/data_format.md): standard HDF5 schema and field conventions.
- [docs/data_generation.md](docs/data_generation.md): simulation generation entry points and PiPER scene repositories.
- [docs/release_inventory.md](docs/release_inventory.md): paper release counts, formats, and subset paths.
- [docs/webpage_assets.md](docs/webpage_assets.md): concise copy material for a dataset/devkit project webpage.

## Benchmark And Challenge Code

Use the scene repositories for benchmark environments, Isaac Lab setup, and scene-specific execution instructions:

```text
https://github.com/rocochallenge/gearboxAssembly
https://github.com/rocochallenge/taskBoardAssembly
```
