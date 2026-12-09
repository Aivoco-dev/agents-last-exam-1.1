# Agents’ Last Exam v1.1

**122 tasks · ale_run and ALE-Claw · Vision Large · optional continual learning**

## Start

1. Install Python 3.9+, Git, uv, and the official ALE host dependencies on a supported Linux host. The launcher checks out the pinned release and installs the locked Python dependencies.
2. Set `VISPARK_LAB_API` in this repository’s `.env`. Copy `.env.example` if needed.
3. Set `ALE_ENVIRONMENT` in `.env` to an official ALE environment YAML. Run `./start --prepare` to download the pinned environment examples. Configure the provider using the upstream setup guide. Full runs need Linux, Windows, and GPU coverage.
4. Double-click `Start.command` or run `./start` to run all 122 tasks. Set `BENCH_WORKERS` in `.env` to change default concurrency when continual learning is off.

```sh
./start --plan
./start --task visual_media/music_transcription
```

ALE provisions and grades each environment. Each task has a five-hour execution limit.

## Continual learning

Set `CONTINUAL_LEARNING=on` or `CONTINUAL_LEARNING=off` in this repo’s `.env` for one-click runs. The default is on. You can override it for a single run:

```sh
./start --continual-learning
./start --no-continual-learning
./start --plan --no-continual-learning
```

With continual learning on, each benchmark run starts with empty weights. Each task starts with a fresh conversation and inherits the latest weights from the run. Tasks run sequentially with `--workers 1`. Repeat `--task` in the order you want, including any task you want to revisit. A revisit inherits the latest weights, including learning from intervening tasks. Weights are discarded when the run ends.

With continual learning off, tasks can run in parallel. `run.json` records the selected mode and task list.

## Results

When a run revisits a task, each attempt has its own directory under `results/<run>/attempts/<number>/`.

Open `results/<run>/summary.json` for the mean rubric score, strict pass rate, and ungraded tasks. `run.json` records the release, settings, and task IDs. Each task directory contains the official evaluator output, runner log, and Vision usage.

[Official ALE v1.1 setup](https://github.com/rdi-berkeley/agents-last-exam/blob/main/docs/releases/v1.1.md)

## Task instrumentation

The benchmark's own question is kept verbatim in `tasks_pack/`, next to the restatement the harness derives from it
on every attempt, before any work starts. `task_spec.py` loads the pair and fails a run when a task has no
documented restatement; [INSTRUMENTATION.md](INSTRUMENTATION.md) explains the step and why it exists.

```sh
python3 -c "import json, task_spec; print(task_spec.verify([t['id'] for t in json.load(open('tasks_pack/index.json'))['tasks']]))"
```

Each run directory carries `task_pack.json`, and each trial record carries `task_checksum`, so a result can be
traced back to the exact question and restatement behind it.
