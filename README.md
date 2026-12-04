# Agents’ Last Exam v1.1
 
**122 tasks · ale_run and ALE-Claw · Vision CLv1 (550B) · optional continual learning**
 
## What we're testing
 
This repo runs Agents' Last Exam v1.1 against **Vision CLv1**, AIVOCO's 550-billion-parameter continual learning model.
 
Most models are static: their weights are fixed once training ends, and anything they pick up during a task disappears when the context window closes. Vision CLv1 is built to keep learning after deployment. It updates its weights at inference time, from the live environment it is working in, so what it learns on one step carries into the next.
 
Agents' Last Exam is long-horizon expert work: 122 tasks across finance, engineering, medicine, the physical and life sciences, maths and visual media, each in its own provisioned environment with up to five hours to finish. Here Vision CLv1 runs with continual learning on, so it carries what it learns from one task to the next across the whole benchmark.
 
More on the model: [aivoco.com/visionclv1](https://aivoco.com/visionclv1)
 
**Try the continual learning model API:** [lab.vispark.in](https://lab.vispark.in/#vision)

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
