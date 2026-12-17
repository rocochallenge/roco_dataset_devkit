# Automatic Simulation Data Generation

## PiPER scene repositories

PiPER generation is maintained in the scene repositories, separately from the
legacy Galaxea generator bundled in this devkit:

- [Gearbox assembly (`main`)](https://github.com/rocochallenge/gearboxAssembly/tree/main)
- [Industrial board assembly (`main`)](https://github.com/rocochallenge/taskBoardAssembly/tree/main)

Follow each repository's setup instructions and run its commands from that
repository. The gearbox workflow requires Isaac Sim 5.1.0, Isaac Lab 2.3.0,
Python 3.11, uv, Git LFS, and the repository's assets. For example, after
setting up the gearbox repository on Linux and activating its environment:

```bash
source scripts/env.sh
python scripts/collect_assembly_data.py \
  --robot piper --successes 10 --seed-start 42 --max-attempts 50 \
  --output "$PWD/data/piper_batch" --runtime-label workstation-isaacsim5.1
```

The collector accepts verified successful full assemblies; cameras are enabled
automatically. Consult the gearbox README for asset setup, resume behavior,
optional `--fast_physics`, recording details, and the smoke check. Its raw
recordings are 20 Hz HDF5, whereas the paper's PiPER gearbox simulation subset
is listed as LeRobot v3. This devkit does not provide an HDF5-to-LeRobot
conversion.

For the industrial board, follow the board repository's Linux setup (Isaac Sim
5.1.0, Python 3.11, `uv`, and Git LFS). From that repository's root, install
the collector dependency and run a pilot before continuing the batch:

```bash
git lfs pull
uv sync
uv pip install --python .venv/bin/python 'lerobot==0.4.4'
.venv/bin/python scripts/generate_piper_training_cases.py --stop 1
# Inspect the pilot and its validation report before collecting the full batch.
.venv/bin/python scripts/generate_piper_training_cases.py
```

The default target is 100 accepted episodes, recorded at 30 Hz in LeRobot v3
under `artifacts/piper_training_ijrr_v1/piper/lerobot/`. The driver resumes
accepted cases and retries failures; `--keep-partial-success` separately saves
eligible partial demonstrations. All nine task grades and the final seating
checks must pass for a full success. The teacher uses ground-truth part poses,
and some placements are simulation assisted. See the board repository's
[PiPER setup](https://github.com/rocochallenge/taskBoardAssembly/blob/main/docs/piper_setup.md)
for asset preparation, validation, resume constraints, and dataset details.

The PiPER gearbox policy is for full assembly; the separate recovery tasks
require their own PiPER policies. Do not assume that the legacy command below
selects PiPER or runs the industrial board task.

## Bundled Galaxea gearbox generator

The Isaac Lab environments can generate new simulation rollouts for dataset extension, benchmark debugging, and policy development. The public entry point is:

```bash
roco-generate-dataset
```

## Minimal Example

```bash
roco-generate-dataset \
  --task Template-Galaxea-Lab-External-Direct-v0 \
  --num-episodes 10 \
  --output-dir data/sim/raw \
  --enable_cameras \
  --headless
```

Recovery and partial-state examples:

```bash
roco-generate-dataset \
  --task Gearbox-Partial-Lackfourth \
  --num-episodes 10 \
  --output-dir data/sim/raw_partial \
  --enable_cameras \
  --headless

roco-generate-dataset \
  --task Gearbox-Recovery-Misplacedfourth \
  --num-episodes 10 \
  --output-dir data/sim/raw_recovery \
  --enable_cameras \
  --headless
```

## Config File

The default template is:

```text
configs/data_gen/default.yaml
```

Use it with:

```bash
roco-generate-dataset --config configs/data_gen/default.yaml
```

Command-line arguments override config values.

## Output

The generation script produces raw simulator HDF5 episodes. Convert them to the public standard schema with:

```bash
roco-export-episode \
  data/sim/raw \
  data/sim/standard \
  --sim \
  --recursive
```

The standardized files can then be loaded with:

```bash
roco-load-dataset data/sim/standard --no-images
```

## Notes

- Dataset-only tools do not require Isaac Sim.
- Data generation requires Isaac Sim, Isaac Lab, and the `Galaxea_Lab_External` extension installed in editable mode.
- The current rule-based environments record raw HDF5 during rollout. `scripts/generate_dataset.py` redirects the environment's episode output path into `--output-dir`.
- For large collections, generate raw files first, validate them, and then export into the standard schema.
