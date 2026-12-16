import argparse

from report.exporters import export_csv

EXPORTERS = {
    "csv": export_csv,
}


def main(argv=None):
    parser = argparse.ArgumentParser(description="Export the sales report")
    parser.add_argument("--format", choices=sorted(EXPORTERS), default="csv")
    parser.add_argument("--out", required=True)
    args = parser.parse_args(argv)
    rows = [{"item": "apple", "qty": 3}, {"item": "pear", "qty": 1}]
    print(EXPORTERS[args.format](rows, args.out))


if __name__ == "__main__":
    main()
