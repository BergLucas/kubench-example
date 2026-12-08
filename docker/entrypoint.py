#!/usr/bin/env python3
import csv
import json
import os
import sys
import time
from argparse import ArgumentParser
from pathlib import Path

import json_parser


def main() -> int:
    parser = ArgumentParser()

    parser.add_argument("--repetitions", type=int)
    parser.add_argument("--data-path", type=str)
    parser.add_argument("--targets-path", type=str)
    parser.add_argument("--results-path", type=str)

    args = parser.parse_args()

    index = int(os.environ["JOB_COMPLETION_INDEX"])
    repetitions: int = args.repetitions
    data_path: str = args.data_path
    targets_path: str = args.targets_path
    results_path: str = args.results_path

    with open(targets_path) as f:
        targets = json.load(f)

    with open(data_path) as f:
        data = json.load(f)

    target: dict[str, str] = targets[index]
    function_name = target["function"]
    arg_name = target["arg"]

    functions = vars(json_parser)
    arguments = {
        "decoded": data,
        "encoded": json.dumps(data).encode(),
    }
    function = functions[function_name]
    arg = arguments[arg_name]

    run_path = Path(results_path) / function_name

    run_path.mkdir(parents=True, exist_ok=True)

    metrics_path = run_path / "metrics.csv"

    print(f"function={function_name} repetitions={repetitions}")

    with metrics_path.open("w") as f:
        writer = csv.writer(f)

        writer.writerow(("seconds", "exit"))

        for repeat in range(repetitions):
            started = time.perf_counter()

            try:
                function(arg)
            except BaseException as error:  # noqa: BLE001
                print(f"repeat {repeat}: {error}")
                exit_code = 1
            else:
                exit_code = 0

            seconds = time.perf_counter() - started

            writer.writerow((f"{seconds:.6f}", exit_code))

            print(f"repeat {repeat}: {seconds:.4f}s")

    return 0


if __name__ == "__main__":
    sys.exit(main())
