"""Tiny provider-agnostic LLM wrapper (plain HTTP, only needs `requests`).

Set LLM_PROVIDER to one of: gemini (default), anthropic, mock
  gemini    -> needs GEMINI_API_KEY   (free key: https://aistudio.google.com/apikey)
  anthropic -> needs ANTHROPIC_API_KEY
  mock      -> offline regex stub, ONLY for smoke-testing the pipeline. Never report
               mock results as your AI results.
Override the model with LLM_MODEL (model names change over time - check the provider docs).
"""
import os
import re

import requests

TIMEOUT = 60


def call_llm(system: str, user: str) -> str:
    provider = os.getenv("LLM_PROVIDER", "gemini").lower()
    if provider == "gemini":
        return _gemini(system, user)
    if provider == "anthropic":
        return _anthropic(system, user)
    if provider == "mock":
        return _mock(system, user)
    raise ValueError(f"Unknown LLM_PROVIDER: {provider}")


def _gemini(system, user):
    key = os.environ["GEMINI_API_KEY"]
    model = os.getenv("LLM_MODEL", "gemini-2.0-flash")
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {
        "system_instruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": user}]}],
        "generationConfig": {"temperature": 0},
    }
    r = requests.post(url, params={"key": key}, json=body, timeout=TIMEOUT)
    r.raise_for_status()
    return r.json()["candidates"][0]["content"]["parts"][0]["text"]


def _anthropic(system, user):
    key = os.environ["ANTHROPIC_API_KEY"]
    model = os.getenv("LLM_MODEL", "claude-sonnet-4-5")
    r = requests.post(
        "https://api.anthropic.com/v1/messages",
        headers={"x-api-key": key, "anthropic-version": "2023-06-01"},
        json={
            "model": model,
            "max_tokens": 1500,
            "temperature": 0,
            "system": system,
            "messages": [{"role": "user", "content": user}],
        },
        timeout=TIMEOUT,
    )
    r.raise_for_status()
    return r.json()["content"][0]["text"]


def _mock(system, user):
    """Very naive stub: finds 'Name will/to <task>' sentences. Smoke test only."""
    items = []
    for m in re.finditer(r"([A-Z][a-z]+) (?:will|to|should) ([^.\n]+)", user):
        items.append({"task": m.group(2).strip(), "owner": m.group(1),
                      "deadline": None, "priority": "medium"})
    import json
    return json.dumps({"meeting_title": None, "action_items": items, "decisions": []})
