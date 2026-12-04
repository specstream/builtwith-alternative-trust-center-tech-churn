"""How many AI vendor adoptions leave no trace in a company's homepage HTML?

    python invisible_ai_check.py                 # the open sample from Hugging Face
    python invisible_ai_check.py --csv sample.csv --out result.csv

Standard library only. It reads the open sample of SpecStream's SaaS tech churn dataset (vendors
added to or removed from companies' published subprocessor lists, CC BY 4.0), keeps every
"Added" row whose vendor is an AI model vendor, fetches each company's homepage once (one a second),
and searches the raw HTML, inline scripts included, for the vendor's name or domain. Linked script
files are not fetched. Any mention counts as visible, even marketing copy, so the test is generous
to the HTML side.
"""

from __future__ import annotations

import argparse
import collections
import csv
import io
import sys
import time
import urllib.request

SAMPLE = ("https://huggingface.co/datasets/SpecStreamAI/"
          "saas-tech-churn-vendor-switching-signals-2026/resolve/main/sample.csv")
TOKENS = {
    "Anthropic": ["anthropic", "claude"], "OpenAI": ["openai", "chatgpt"],
    "ElevenLabs": ["elevenlabs"], "OpenRouter": ["openrouter"],
    "AssemblyAI": ["assemblyai"], "Deepgram": ["deepgram"], "Groq": ["groq"],
    "Fireworks AI": ["fireworks.ai"], "Mistral AI": ["mistral"],
}
UA = "Mozilla/5.0 (compatible; invisible-ai-check/1.0)"


def fetch(url: str, timeout: int = 20) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read(3_000_000).decode("utf-8", "replace")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--csv", help="a local copy of the sample (default: download it)")
    ap.add_argument("--out", help="write one row per company and vendor to this CSV")
    ap.add_argument("--pause", type=float, default=1.0, help="seconds between homepages")
    args = ap.parse_args()
    text = open(args.csv, encoding="utf-8").read() if args.csv else fetch(SAMPLE, 120)
    rows = [r for r in csv.DictReader(io.StringIO(text)) if r.get("Change") == "Added" and r.get("Vendor") in TOKENS]
    by_domain: dict[str, set[str]] = collections.defaultdict(set)
    for r in rows:
        by_domain[r["Domain"].strip().lower()].add(r["Vendor"])
    seen = []
    for n, (domain, vendors) in enumerate(sorted(by_domain.items()), 1):
        try:
            html = fetch(f"https://{domain}/").lower()
        except Exception:  # an unreachable homepage is left out, as in the full measurement
            continue
        for vendor in sorted(vendors):
            seen.append((domain, vendor, any(t in html for t in TOKENS[vendor])))
        print(f"{n}/{len(by_domain)} {domain}", file=sys.stderr)
        time.sleep(args.pause)
    if not seen:
        raise SystemExit("no homepage answered")
    per = collections.defaultdict(lambda: [0, 0])
    for _, vendor, visible in seen:
        per[vendor][0] += 1
        per[vendor][1] += visible
    print(f"{'vendor':14}{'additions':>10}{'in homepage HTML':>18}")
    for vendor, (count, visible) in sorted(per.items(), key=lambda kv: -kv[1][0]):
        print(f"{vendor:14}{count:>10}{visible:>18}")
    hidden = sum(not v for _, _, v in seen)
    print(f"{len(seen)} AI vendor additions at {len({d for d, _, _ in seen})} companies; "
          f"{hidden} ({hidden / len(seen):.0%}) not visible in homepage HTML")
    if args.out:
        with open(args.out, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["domain", "vendor", "in_homepage_html"])
            writer.writerows(seen)
    return 0


if __name__ == "__main__":
    sys.exit(main())
