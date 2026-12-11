# kubench-example

A minimal [kubench](https://github.com/BergLucas/kubench) benchmark:
**how fast is `orjson` compared to the stdlib `json` module?**

Two images (one per parser), two targets (`loads`, `dumps`), one big payload, ten
repetitions.

## Run it

```bash
uv tool install git+https://github.com/BergLucas/kubench

cp .env.example .env  # fill in ssh target, namespace, claim

kubench build

# Locally
kubench test

# In a cluster
kubench render
kubench push
kubench data-sync
kubench submit
kubench watch
kubench results-sync
```

Each pod reads `JOB_COMPLETION_INDEX` and maps it to a target and a repetition
(`target = index % len(targets)`, `repeat = index // len(targets)`), then writes
a `<repeat>.csv` (seconds, exit) under `results/<config>/<target>/`.
