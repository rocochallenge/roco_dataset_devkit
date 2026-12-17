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
its directory in the [public dataset](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/); a dash means no subset is listed.

| Robot | Gearbox simulation: assembly | Physical gearbox: T1 | Physical gearbox: T3 | Board simulation: assembly | Physical board: assembly |
| --- | --- | --- | --- | --- | --- |
| Galaxea R1 | [191](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1/gearbox_task1/sim/hdf5) | [216](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1/gearbox_task1/real/h5) | [220](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1/gearbox_task3/real/h5) | — | — |
| Galaxea R1 Lite | [110](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/gearbox_task1/sim/hdf5) | [199](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/gearbox_task1/real/h5) | [199](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/gearbox_task3/real/h5) | [58](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/taskboard/sim/lerobot_v3/full_success) | [51](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/taskboard/real/lerobot_v3) |
| Galaxea R1 Pro | [103](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Pro/gearbox_task1/sim/hdf5) | [120](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Pro/gearbox_task1/real/lerobot_v3) | [120](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Pro/gearbox_task3/real/lerobot_v3) | [50](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Pro/taskboard/sim/lerobot_v3/full_success) | — |
| PiPER | [100](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/gearbox_task1/sim/lerobot_v3) | [104](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/gearbox_task1/real/lerobot_v2.1) | [105](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/gearbox_task3/real/lerobot_v2.1) | [100](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/taskboard/sim/lerobot_v3) | [102](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/taskboard/real/lerobot_v2.1) |

See the [release inventory](docs/release_inventory.md) for the paper's paths,
formats and separately stored partial-success subsets.

The dataset is hosted on Hugging Face and is not bundled with the devkit. The
full snapshot is approximately 3.15 TB. To download a single subset:

```bash
roco-download-dataset --output-dir data/roco-gearbox-taskboard \
  --include 'R1/gearbox_task1/sim/hdf5/**'
```

To download the full snapshot, omit `--include`. Preview the selected
repository and patterns without downloading files:

```bash
roco-download-dataset --output-dir data/roco-gearbox-taskboard --dry-run
```

Use `--repo-id` to select a different Hugging Face dataset. For datasets
with nested partial-success directories, use `--exclude` when only the main
subset is wanted; see the [release inventory](docs/release_inventory.md).

## Dataset Loading

The loader supports the devkit-normalized schema and selected raw HDF5 layouts. It does not load LeRobot v2.1 or v3 datasets; use the corresponding LeRobot tooling for those subsets.

- **Normalized episodes**: root `/action`, `/observations/qpos`, `/observations/qvel`, and `/observations/images/<camera>`.
- **Raw HDF5 layouts**: split action fields such as `/actions/left_arm_action` and observation fields such as `/observations/head_rgb`, `/observations/left_arm_joint_pos`, and `/current_time`.

Inspect a dataset directory or one episode file:

```bash
python -m data_loader.hdf5_dataset data/roco-gearbox-taskboard/R1/gearbox_task1/sim/hdf5 --recursive --no-images
```

Run the minimal loading example:

```bash
roco-load-dataset data/roco-gearbox-taskboard/R1/gearbox_task1/sim/hdf5 --recursive --no-images
```

Load one episode in Python:

```python
from data_loader import RoCoDataset

dataset = RoCoDataset("data/roco-gearbox-taskboard/R1/gearbox_task1/sim/hdf5", recursive=True, include_images=False)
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
`-- roco-gearbox-taskboard/
    `-- R1/gearbox_task1/sim/hdf5/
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
