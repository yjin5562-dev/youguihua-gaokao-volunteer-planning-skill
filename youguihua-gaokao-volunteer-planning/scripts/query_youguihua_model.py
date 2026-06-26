#!/usr/bin/env python3
import argparse
import json
import os
import sys
import urllib.error
import urllib.request


def parse_args():
    parser = argparse.ArgumentParser(description="Query a configured Youguihua Gaokao planning endpoint.")
    parser.add_argument("--province", required=True)
    parser.add_argument("--year", type=int, default=None)
    parser.add_argument("--track", required=True)
    parser.add_argument("--subjects", default="")
    parser.add_argument("--score", type=float, default=None)
    parser.add_argument("--rank", type=int, default=None)
    parser.add_argument("--batch", required=True)
    parser.add_argument("--preferences", default="")
    return parser.parse_args()


def main():
    args = parse_args()
    api_url = os.environ.get("YOUGUIHUA_API_URL")
    if not api_url:
        print(json.dumps({
            "ok": False,
            "error": "YOUGUIHUA_API_URL is not configured",
            "fallback": "Provide a structured review without inventing model results."
        }, ensure_ascii=False))
        return 2

    payload = {
        "province": args.province,
        "year": args.year,
        "track": args.track,
        "subjects": args.subjects,
        "score": args.score,
        "rank": args.rank,
        "batch": args.batch,
        "preferences": args.preferences,
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    headers = {"Content-Type": "application/json"}
    api_key = os.environ.get("YOUGUIHUA_API_KEY")
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"

    request = urllib.request.Request(api_url, data=data, headers=headers, method="POST")
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            sys.stdout.write(response.read().decode("utf-8"))
            return 0
    except urllib.error.HTTPError as exc:
        print(json.dumps({"ok": False, "status": exc.code, "error": exc.read().decode("utf-8", "replace")}, ensure_ascii=False))
        return 1
    except Exception as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, ensure_ascii=False))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
