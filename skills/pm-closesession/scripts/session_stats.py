#!/usr/bin/env python3
"""Session statistics for pm-closesession.

Reads the Claude Code transcript for the current session (a .jsonl file under
~/.claude/projects/<cwd-slug>/) and prints JSON: session id, folder, first and
last timestamps, elapsed minutes, model(s), and token totals.

Usage: session_stats.py [--cwd PATH] [--transcript FILE]
Exits 2 with {"error": ...} when no transcript can be found, so the caller can
fall back to estimating.
"""
import argparse, glob, json, os, re, sys
from datetime import datetime


def find_transcript(cwd):
    slug = re.sub(r"[^A-Za-z0-9]", "-", cwd)
    files = glob.glob(os.path.expanduser(f"~/.claude/projects/{slug}/*.jsonl"))
    return max(files, key=os.path.getmtime) if files else None


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cwd", default=os.getcwd())
    ap.add_argument("--transcript")
    a = ap.parse_args()
    path = a.transcript or find_transcript(a.cwd)
    if not path or not os.path.exists(path):
        print(json.dumps({"error": "no transcript found", "cwd": a.cwd}))
        sys.exit(2)

    first = last = None
    session_id = cwd = None
    models, seen = {}, set()
    tok = {"input": 0, "cache_creation": 0, "cache_read": 0, "output": 0}
    user_turns = 0
    for line in open(path, encoding="utf-8"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("timestamp"):
            t = ts(e["timestamp"])
            first = t if first is None or t < first else first
            last = t if last is None or t > last else last
        session_id = session_id or e.get("sessionId")
        cwd = cwd or e.get("cwd")
        m = e.get("message") or {}
        if e.get("type") == "user" and isinstance(m.get("content"), str):
            user_turns += 1
        u = m.get("usage")
        if e.get("type") == "assistant" and u:
            key = m.get("id") or e.get("uuid")
            if key in seen:  # streamed messages repeat; count each once
                continue
            seen.add(key)
            if m.get("model"):
                models[m["model"]] = models.get(m["model"], 0) + 1
            tok["input"] += u.get("input_tokens", 0) or 0
            tok["cache_creation"] += u.get("cache_creation_input_tokens", 0) or 0
            tok["cache_read"] += u.get("cache_read_input_tokens", 0) or 0
            tok["output"] += u.get("output_tokens", 0) or 0

    new_tokens = tok["input"] + tok["cache_creation"] + tok["output"]
    print(json.dumps({
        "transcript": path,
        "session_id": session_id,
        "folder": cwd or a.cwd,
        "first_timestamp_utc": first.isoformat() if first else None,
        "last_timestamp_utc": last.isoformat() if last else None,
        "first_local": first.astimezone().strftime("%Y-%m-%d %H:%M %Z") if first else None,
        "last_local": last.astimezone().strftime("%Y-%m-%d %H:%M %Z") if last else None,
        "elapsed_minutes": round((last - first).total_seconds() / 60) if first and last else None,
        "models": models,
        "model_calls": len(seen),
        "user_prompts": user_turns,
        "tokens": tok,
        "tokens_new": new_tokens,
        "tokens_total_processed": new_tokens + tok["cache_read"],
    }, indent=2))


if __name__ == "__main__":
    main()
