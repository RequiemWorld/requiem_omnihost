import argparse
from omnihost.hosting import run_server


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", required=True)
    parser.add_argument("--port", type=int, required=True)
    arguments = parser.parse_args()
    run_server(host=arguments.host, port=arguments.port)


if __name__ == "__main__":
    main()