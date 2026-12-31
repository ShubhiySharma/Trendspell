import argparse
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SRC_DIR = PROJECT_ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from trendspell.population.affinity import AFFINITY_WEIGHTS
from trendspell.population.population_generator import generate_population
from trendspell.utils.serialization import export_population
from trendspell.validation.population_validator import (
    PopulationValidationError,
    population_summary,
    validate_population,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Generate a synthetic Trendspell Phase 1 population."
    )
    parser.add_argument("--creators", type=int, default=15, help="number of creators")
    parser.add_argument("--viewers", type=int, default=150, help="number of viewers")
    parser.add_argument("--seed", type=int, default=42, help="random seed")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    if args.creators < 0 or args.viewers < 0:
        print("Creator and viewer counts must be non-negative.", file=sys.stderr)
        return 2

    population = generate_population(args.creators, args.viewers, args.seed)
    try:
        validate_population(
            population,
            expected_creators=args.creators,
            expected_viewers=args.viewers,
            affinity_weights=AFFINITY_WEIGHTS,
        )
    except PopulationValidationError as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        return 1

    summary = export_population(
        population,
        PROJECT_ROOT / "data" / "generated",
        args.seed,
        args.creators,
        args.viewers,
    )
    viewer_summary = summary["summary"]["viewer_statistics"]
    creator_summary = summary["summary"]["creator_statistics"]
    affinity_summary = summary["summary"]["affinity_statistics"]

    print("Trendspell Phase 1 population generated")
    print(f"  Creators: {len(population.creators)}")
    print(f"  Viewers: {len(population.viewers)}")
    print(f"  Affinity relationships: {len(population.relationships)}")
    print(f"  Seed: {args.seed}")
    print(f"  Creator niches: {creator_summary['by_niche']}")
    print(f"  Viewer city types: {viewer_summary['by_geographic_category']}")
    print(
        "  Affinity range: "
        f"{affinity_summary['minimum']:.6f} to {affinity_summary['maximum']:.6f}"
        f" (mean {affinity_summary['mean']:.6f})"
    )
    print("  Export directory: data/generated")
    print("  Synthetic population; not nationally representative.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
