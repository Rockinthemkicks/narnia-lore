"""
Pre-flight check (free): does ElevenLabs have enough credits to narrate what's left of an episode?
A run that stops mid-narration has already spent money (Dec 10: stopped at clip 29 of 39).

  python3 -m modules.agent.voice_credits episodes/narnia/<slug>

Counts only clips that still need making (cached clips are free). Stops the run (exit 1) when credits
are short. If the balance can't be read, it warns and lets the run go on: the key may simply lack the
"User: read" permission, and the budget limits still apply.
"""
import argparse
import sys

import requests

from ..costs import NARRATION_CREDIT_MULTIPLIER
from ..narration import DEFAULT_MODEL_ID

URL = "https://api.elevenlabs.io/v1/user/subscription"
MARGIN = 1.05  # small safety margin


def balance(api_key, get=requests.get):
    """(credits left in the plan, allowed overage: a number or "unlimited"), or raises RuntimeError."""
    try:
        r = get(URL, headers={"xi-api-key": api_key}, timeout=30)
    except requests.RequestException as e:
        raise RuntimeError(e.__class__.__name__) from None
    if r.status_code != 200:
        raise RuntimeError(f"HTTP {r.status_code}")
    try:
        d = r.json()
        extra = d.get("max_credit_limit_extension", d.get("max_character_limit_extension")) or 0
        return int(d["character_limit"]) - int(d["character_count"]), extra if extra == "unlimited" else int(extra)
    except (ValueError, KeyError, TypeError):
        raise RuntimeError("unexpected answer") from None


def check(characters, api_key, get=requests.get):
    need = int(characters * NARRATION_CREDIT_MULTIPLIER.get(DEFAULT_MODEL_ID, 1.0) * MARGIN)
    if characters == 0:
        return True, "Voice credits: every clip is already made, none needed."
    try:
        left, extra = balance(api_key, get)
    except RuntimeError as e:
        return True, f"::warning::Couldn't read the ElevenLabs balance ({e}); this run needs about {need:,} credits. Continuing."
    msg = f"Voice credits: about {need:,} needed, {left:,} left."
    if left >= need:
        return True, msg
    if extra == "unlimited" or left + extra >= need:
        return True, f"::warning::{msg} The plan allows going over its limit, so continuing."
    return False, (f"::error::{msg} Nothing was spent. Add ElevenLabs credits or wait for the monthly reset, then run again. "
                   "If the owner has a prepaid balance that isn't counted here, she can run it with the credits check set to skip.")


def characters_left(production):
    from ..gaming import pipeline
    from ..gaming.config import load_production
    prod = load_production(production)
    args = argparse.Namespace(max_run_cost=None, episode_budget=None, total_budget=None)
    return pipeline._estimate(prod, pipeline._read(prod, "script.json"), args)["narration"]["characters"]


if __name__ == "__main__":
    import os
    ok, msg = check(characters_left(os.path.join(sys.argv[1], "production.json")), os.environ.get("ELEVENLABS_API_KEY", ""))
    print(msg)
    sys.exit(0 if ok else 1)
