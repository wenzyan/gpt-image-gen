#!/usr/bin/env python3
"""
Generate a research figure using OpenAI gpt-image-2.

Usage:
    export OPENAI_API_KEY="sk-..."
    export OPENAI_BASE_URL="https://api.openai.com/v1"  # optional

    # Interactive: paste prompt, then Ctrl+D
    python gen_figure.py

    # From file
    python gen_figure.py --prompt prompt.txt

    # Landscape (recommended for architecture diagrams)
    python gen_figure.py --prompt prompt.txt --size 1536x1024

    # Custom output path
    python gen_figure.py --prompt prompt.txt --out figures/arch.png
"""

import argparse
import base64
import os
import sys

import requests


VALID_SIZES = {"1024x1024", "1536x1024", "1024x1536"}


def parse_args():
    p = argparse.ArgumentParser(description="Generate a figure via gpt-image-2.")
    p.add_argument("--prompt", help="Path to a text file containing the prompt.")
    p.add_argument(
        "--size",
        default="1536x1024",
        choices=VALID_SIZES,
        help="Image size. Default: 1536x1024 (landscape, recommended for architecture diagrams).",
    )
    p.add_argument(
        "--out",
        default="figures/ai_generated/output.png",
        help="Output file path. Default: figures/ai_generated/output.png",
    )
    return p.parse_args()


def load_prompt(path):
    with open(path, encoding="utf-8") as f:
        return f.read().strip()


def read_stdin_prompt():
    print("Enter your prompt (Ctrl+D when done):")
    return sys.stdin.read().strip()


def generate(prompt, size, api_key, base_url):
    resp = requests.post(
        f"{base_url}/images/generations",
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        json={"model": "gpt-image-2", "prompt": prompt, "n": 1, "size": size},
        timeout=180,
    )
    resp.raise_for_status()
    return resp.json()["data"][0]["b64_json"]


def main():
    args = parse_args()

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        sys.exit("ERROR: OPENAI_API_KEY environment variable not set.")

    base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")

    prompt = load_prompt(args.prompt) if args.prompt else read_stdin_prompt()
    if not prompt:
        sys.exit("ERROR: Empty prompt.")

    out_path = args.out
    os.makedirs(os.path.dirname(out_path) if os.path.dirname(out_path) else ".", exist_ok=True)

    print(f"Generating ({args.size}) via {base_url} ...")
    b64 = generate(prompt, args.size, api_key, base_url)

    with open(out_path, "wb") as f:
        f.write(base64.b64decode(b64))

    print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()
