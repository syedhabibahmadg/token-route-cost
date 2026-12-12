# Token Route Cost

Compare the estimated cost of the same token workload across candidate models. Supply each model's USD price per million input and output tokens. Results are sorted by cost.

Clone the repository and run with Python 3.10 or later. No dependencies are required.

    python -B cost.py --input-tokens 100000 --output-tokens 20000 --model A 3 8 --model B 2 4

    B: $0.280000
    A: $0.460000

Prices in this example are fictional. The calculation covers standard input and output tokens at the supplied rates. Include any additional fees separately when comparing actual invoices.

Run tests with `python -B -m unittest -v`.
