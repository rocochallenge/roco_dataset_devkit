# Paper release inventory

The paper's 17 subsets are published in the [RoCo gearbox and taskboard
dataset](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/).
The table shows each paper count and its exact, case-sensitive directory.
Gearbox T1 is assembly; physical T3 is fault recovery by replacing an incorrect
gear. A dash means the paper lists no subset.

| Robot | Gearbox simulation: assembly | Physical gearbox: T1 | Physical gearbox: T3 | Board simulation: assembly | Physical board: assembly |
| --- | --- | --- | --- | --- | --- |
| Galaxea R1 | [191 — `R1/gearbox_task1/sim/hdf5`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1/gearbox_task1/sim/hdf5) | [216 — `R1/gearbox_task1/real/h5`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1/gearbox_task1/real/h5) | [220 — `R1/gearbox_task3/real/h5`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1/gearbox_task3/real/h5) | — | — |
| Galaxea R1 Lite | [110 — `R1_Lite/gearbox_task1/sim/hdf5`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/gearbox_task1/sim/hdf5) | [199 — `R1_Lite/gearbox_task1/real/h5`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/gearbox_task1/real/h5) | [199 — `R1_Lite/gearbox_task3/real/h5`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/gearbox_task3/real/h5) | [58 — `R1_Lite/taskboard/sim/lerobot_v3/full_success`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/taskboard/sim/lerobot_v3/full_success) | [51 — `R1_Lite/taskboard/real/lerobot_v3`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Lite/taskboard/real/lerobot_v3) |
| Galaxea R1 Pro | [103 — `R1_Pro/gearbox_task1/sim/hdf5`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Pro/gearbox_task1/sim/hdf5) | [120 — `R1_Pro/gearbox_task1/real/lerobot_v3`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Pro/gearbox_task1/real/lerobot_v3) | [120 — `R1_Pro/gearbox_task3/real/lerobot_v3`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Pro/gearbox_task3/real/lerobot_v3) | [50 — `R1_Pro/taskboard/sim/lerobot_v3/full_success`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/R1_Pro/taskboard/sim/lerobot_v3/full_success) | — |
| PiPER | [100 — `Piper/gearbox_task1/sim/lerobot_v3`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/gearbox_task1/sim/lerobot_v3) | [104 — `Piper/gearbox_task1/real/lerobot_v2.1`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/gearbox_task1/real/lerobot_v2.1) | [105 — `Piper/gearbox_task3/real/lerobot_v2.1`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/gearbox_task3/real/lerobot_v2.1) | [100 — `Piper/taskboard/sim/lerobot_v3`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/taskboard/sim/lerobot_v3) | [102 — `Piper/taskboard/real/lerobot_v2.1`](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/tree/main/Piper/taskboard/real/lerobot_v2.1) |

The directory names identify HDF5/H5, LeRobot v2.1 or LeRobot v3 formats.
LeRobot directories are self-contained dataset roots; the devkit's loader and
exporter support selected HDF5 layouts, while LeRobot datasets require
compatible LeRobot tooling. The published archive also contains additional
subsets beyond the paper table; see its [dataset card](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard)
and [source inventory](https://huggingface.co/datasets/rocochallenge1/roco-gearbox-taskboard/blob/main/SOURCES.csv).

The PiPER gearbox simulation directory has 100 successful episodes and a
separate `score4/` dataset with 14 partial episodes. PiPER board simulation
has 100 full successes and a separate `partial_success/` dataset with 25
partial episodes. They have independent episode indices and are not included
in the paper's counts. The 51 R1 Lite physical-board episodes were selected
by scene; full assembly success has not been audited.

Download a selected subset with the devkit:

```bash
roco-download-dataset --output-dir data/roco-gearbox-taskboard \
  --include 'R1_Lite/taskboard/sim/lerobot_v3/full_success/**'
```

For a dataset with a nested partial-success root, exclude that root to obtain
only the full-success dataset:

```bash
roco-download-dataset --output-dir data/roco-gearbox-taskboard \
  --include 'Piper/taskboard/sim/lerobot_v3/**' \
  --exclude 'Piper/taskboard/sim/lerobot_v3/partial_success/**'
```

See [data generation](data_generation.md) for the two simulator projects.
