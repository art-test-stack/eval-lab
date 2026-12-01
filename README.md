# eval-lab

Evaluate language models and compare checkpoints on CORE, ARC, MMLU, GSM8K,
GPQA, HumanEval, and synthetic spelling tasks. The Transformers backend can
load a Hugging Face checkpoint or evaluate a model already held by a trainer.

## Run an evaluation

From the repository root with Python 3.14 and uv:

```bash
uv sync --locked --group dev
uv run --locked python -m eval_lab.cli.compare \
  --model 'Baseline=openai-community/gpt2' \
  --tasks arc_easy --max-per-task 16 --device-type cpu
```

Add another `--model 'Label=MODEL_OR_LOCAL_CHECKPOINT'` to score it on the same
examples. The comparison writes scores, predictions, and plots under
`~/.cache/rl_lab/reports`. Set `RLLAB_CACHE_DIR` to reuse an existing rl-lab
checkpoint or cache directory. HumanEval and optional Python tool calls execute
model-generated code. Run those evaluations in an isolated environment.

Experiments can import `eval_lab.eval.evaluate_task` and the task adapters from
`eval_lab.tasks` directly. The individual benchmark commands also work from an
installation of the package. Comparing models with plots requires Matplotlib,
included in the development group.

See the [comparison and task guide](docs/task-evaluation-scripts.md) for scoring
protocols and [CORE output](docs/core-evaluation.md) for aggregate metrics.
Run the CPU suite with `uv run --locked pytest`.

## Source layout

- [Evaluation scripts](scripts/eval) invoke the [packaged CLI implementations](src/eval_lab/cli).
- [Evaluator](src/eval_lab/eval/evaluator.py) scores tasks through the
  [inference engines](src/eval_lab/engines).
- [Causal model wrapper](src/eval_lab/model.py) returns per-token losses and predictions.
- [Transformers generation example](scripts/tf_engines.py) compares single and batched prompts.

## Origins

The original top-level modules were extracted from the
[nanochat tasks directory](https://github.com/karpathy/nanochat/tree/master/tasks).
The packaged evaluation pipeline comes from
[rl-lab at 1f947f5](https://github.com/art-test-stack/rl-lab/tree/1f947f5563a3252c9ca704b4ec4ca48cd5bc24f8).
