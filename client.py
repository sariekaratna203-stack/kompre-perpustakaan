"""Klien terminal untuk demonstrasi request dan response JSON."""

import argparse
import json
import urllib.error
import urllib.request


def main():
    parser = argparse.ArgumentParser(description="Klien API perpustakaan")
    commands = parser.add_subparsers(dest="action", required=True)
    commands.add_parser("list")
    for action in ("detail", "borrow", "return"):
        command = commands.add_parser(action)
        command.add_argument("id", type=int)
        if action == "borrow":
            command.add_argument("borrower")
    args = parser.parse_args()

    url = "http://localhost:8000/books"
    if args.action != "list":
        url += f"/{args.id}"
    options = {}
    if args.action in ("borrow", "return"):
        url += f"/{args.action}"
        options["method"] = "POST"
    if args.action == "borrow":
        options["data"] = json.dumps({"borrower": args.borrower}).encode("utf-8")
        options["headers"] = {"Content-Type": "application/json"}
    request = urllib.request.Request(url, **options)
    try:
        with urllib.request.urlopen(request, timeout=5) as response:
            show_response(response)
    except urllib.error.HTTPError as error:
        with error:
            show_response(error)
        return 1
    except (urllib.error.URLError, TimeoutError):
        print("API tidak dapat dihubungi. Pastikan server berjalan di port 8000.")
        return 1
    return 0


def show_response(response):
    print(f"HTTP {response.code}")
    print(json.dumps(json.load(response), indent=2, ensure_ascii=False))


if __name__ == "__main__":
    raise SystemExit(main())
