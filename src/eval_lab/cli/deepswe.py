"""DeepSWE requires an external agent and verifier. See docs/tasks/deepswe.md."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    parser.error("DeepSWE requires an external agent and verifier. See docs/tasks/deepswe.md.")


if __name__ == "__main__":
    main()
