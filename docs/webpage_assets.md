# Webpage Assets for Dataset and Devkit Presentation

Use this page as copy material for a project website section focused on the dataset/devkit value of the repository.

## Repository

```text
https://github.com/rocochallenge/roco_dataset_devkit
```

## One-Line Description

RoCo Dataset Devkit provides HDF5 loading, standardization, inspection, and preview tools for robotic assembly demonstrations, with links to simulation generation for gearbox and industrial board scenes.

## Install Dataset Devkit

```bash
python -m pip install -e .
```

Install the download extra for Hugging Face access:

```bash
python -m pip install -e ".[download]"
```

Optional extras:

```bash
python -m pip install -e ".[visualization,generation]"
```

## Dataset Download

The paper dataset is available at:

```text
https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/
```

The [paper release inventory](release_inventory.md) lists the 17 subsets,
including PiPER and LeRobot data. The HDF5 loader does not read LeRobot datasets.

```bash
roco-download-dataset --output-dir data/roco-gearbox-taskboard \
  --include 'R1/gearbox_task1/sim/hdf5/**'
```

## Optional Simulation Generation

The devkit includes a lightweight `roco-generate-dataset` entry point for the bundled Galaxea gearbox environment. PiPER generation is maintained in the scene repositories; see [data generation](data_generation.md):

```text
https://github.com/rocochallenge/gearboxAssembly
https://github.com/rocochallenge/taskBoardAssembly
```

## Dataset Loading

```bash
roco-load-dataset data/roco-gearbox-taskboard/R1/gearbox_task1/sim/hdf5 --recursive --no-images
```

## Raw HDF5 Review

```bash
roco-review-hdf5 path/to/episode.h5 --list-only
roco-review-hdf5 path/to/episode.h5 --dataset observations/head_rgb --max-rows 300
```

## Standardize Episodes

```bash
roco-export-episode path/to/raw_episode.hdf5 data/sim/episode_000000.hdf5 --sim
```

## Generate Simulation Data

```bash
roco-generate-dataset \
  --task Template-Galaxea-Lab-External-Direct-v0 \
  --num-episodes 10 \
  --output-dir data/sim/raw \
  --enable_cameras \
  --headless
```

## Data Modalities

- Camera observations, states and actions vary by subset.
- Check each subset's metadata for cameras, depth units, sampling rate and schema.

## Benchmark And Challenge Code

```text
https://github.com/rocochallenge/gearboxAssembly
https://github.com/rocochallenge/taskBoardAssembly
```
