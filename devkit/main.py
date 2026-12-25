import argparse

def main():
    parser = argparse.ArgumentParser(
        prog="devkit",
        description="DevKit - Developer Toolkit"
    )

    parser.add_argument(
        "--version",
        action="version",
        version="DevKit 0.1.0"
    )

    parser.parse_args()

if __name__ == "__main__":
    main()