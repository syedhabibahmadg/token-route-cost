"""Compare model prices for the same token workload."""
import argparse
from decimal import Decimal, DecimalException

MILLION = Decimal(1_000_000)


def rate(value):
    try:
        number = Decimal(value)
    except DecimalException:
        raise argparse.ArgumentTypeError("expected a decimal price") from None
    if not number.is_finite() or number < 0:
        raise argparse.ArgumentTypeError("expected a finite nonnegative price")
    return number


def estimate(input_tokens, output_tokens, input_rate, output_rate):
    return (input_tokens * input_rate + output_tokens * output_rate) / MILLION


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-tokens", required=True, type=int)
    parser.add_argument("--output-tokens", required=True, type=int)
    parser.add_argument("--model", action="append", nargs=3, required=True,
                        metavar=("NAME", "INPUT_USD_PER_M", "OUTPUT_USD_PER_M"))
    args = parser.parse_args()
    if min(args.input_tokens, args.output_tokens) < 0:
        parser.error("token counts must be nonnegative")
    results = []
    try:
        for name, input_rate, output_rate in args.model:
            total = estimate(args.input_tokens, args.output_tokens,
                             rate(input_rate), rate(output_rate))
            results.append((total, name))
    except (DecimalException, argparse.ArgumentTypeError) as error:
        parser.error(str(error))
    for total, name in sorted(results):
        print(f"{name}: ${total:.6f}")


if __name__ == "__main__":
    main()
