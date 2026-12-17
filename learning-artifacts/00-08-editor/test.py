import json
import os
import urllib.request

MODEL = os.environ.get("LLM_MODEL", "claude-sonnet-5")


def call_with_sdk():
    try:
        import anthropic
    except ImportError:
        print("Install the SDK: pip install anthropic")
        return


def scale(x: float, k: int) -> float:
    return x * k


scale(3, 1)
x = [1, 2, 3]
