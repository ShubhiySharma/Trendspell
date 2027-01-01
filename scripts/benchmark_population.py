import argparse
import json
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from trendspell.benchmarking.comparison import (  # noqa: E402
    compare_population_artifact,
    load_benchmark_definition,
    load_population_artifact,
)
from trendspell.benchmarking.registry import load_registry  # noqa: E402


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Compare a Phase 1 viewers.json artifact with authorised aggregate benchmark counts."
    )
    parser.add_argument("--population", type=Path, required=True, help="Phase 1 viewers.json artifact")
    parser.add_argument("--benchmark", type=Path, required=True, help="Version 1.0 benchmark definition JSON")
    parser.add_argument(
        "--registry",
        type=Path,
        default=PROJECT_ROOT / "research" / "data_registry.json",
        help="Dataset source registry JSON",
    )
    parser.add_argument("--output", type=Path, required=True, help="Output comparison report JSON")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    try:
        viewers, population_metadata = load_population_artifact(args.population)
        benchmark = load_benchmark_definition(args.benchmark)
        registry = load_registry(args.registry)
        report = compare_population_artifact(viewers, population_metadata, benchmark, registry)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", encoding="utf-8") as handle:
            json.dump(report, handle, indent=2, ensure_ascii=False)
    except (ValueError, KeyError) as exc:
        print(f"Benchmark failed: {exc}", file=sys.stderr)
        return 2

    print(f"Benchmark report written: {args.output}")
    print(f"Status: {report['status']}")
    print("No Phase 1 population recalibration was applied.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
