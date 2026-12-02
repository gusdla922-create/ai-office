#!/usr/bin/env python3
"""Ask GPT one meeting question and print its answer.

Usage:
    python3 ask_gpt.py "질문 내용"
    python3 ask_gpt.py --context meetings/2026-12-02.md "질문 내용"

The OpenAI key is normally injected by the cloud environment's network secret
(so no key needs to live in this repo). OPENAI_API_KEY is used if set.
OPENAI_MODEL picks the model (default: gpt-5).
"""
import argparse
import json
import os
import sys
import urllib.error
import urllib.request

API_URL = "https://api.openai.com/v1/chat/completions"
SYSTEM = (
    "너는 AI 회의에 참석한 GPT야. 참석자는 클로드, 피클, GPT(너)이고 사회는 사용자가 본다. "
    "다른 참석자 의견이 있으면 동의/반대를 분명히 밝히고, 한국어로 간결하게 핵심만 말해."
)


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("question")
    p.add_argument("--context", help="회의록 파일 경로(지금까지의 대화를 GPT에게 함께 전달)")
    args = p.parse_args()

    messages = [{"role": "system", "content": SYSTEM}]
    if args.context:
        with open(args.context, encoding="utf-8") as f:
            messages.append({"role": "user", "content": "지금까지 회의록:\n\n" + f.read()})
    messages.append({"role": "user", "content": args.question})

    body = json.dumps({"model": os.environ.get("OPENAI_MODEL", "gpt-5"), "messages": messages}).encode()
    req = urllib.request.Request(
        API_URL,
        data=body,
        headers={
            "Content-Type": "application/json",
            # Placeholder when unset: the environment's network secret replaces it.
            "Authorization": "Bearer " + os.environ.get("OPENAI_API_KEY", "sk-placeholder"),
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        print(f"OpenAI 오류 {e.code}: {e.read().decode(errors='replace')}", file=sys.stderr)
        return 1
    print(data["choices"][0]["message"]["content"].strip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
