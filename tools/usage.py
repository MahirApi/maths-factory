"""Read current AI usage limits where the tools record them locally.

Codex records its rate limits (5-hour window and weekly window, as used percentages with
reset times) in its session logs under ~/.codex/sessions. Claude Code caches the account's
usage in ~/.claude.json (`cachedUsageUtilization`), refreshed every few minutes while a Claude
session runs on this machine. The limits are per account, so workers on other machines signed
in to the same account count toward this reading. If no reading exists, tools/campaign.py
falls back to counting 5-hour windows.

  python tools/usage.py        print what is known, as JSON
"""

from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path


def _iso(ts: float | None) -> str:
    if not ts:
        return ""
    return dt.datetime.fromtimestamp(ts, dt.timezone.utc).replace(microsecond=0).isoformat().replace("+00:00", "Z")


def codex_limits(max_files: int = 40) -> dict | None:
    root = Path.home() / ".codex" / "sessions"
    if not root.exists():
        return None
    files = sorted(root.rglob("*.jsonl"), key=lambda p: p.stat().st_mtime, reverse=True)[:max_files]
    for f in files:
        try:
            lines = f.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for line in reversed(lines):
            if '"rate_limits"' not in line:
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError:
                continue
            rl = _find(obj, "rate_limits")
            if not isinstance(rl, dict) or not rl.get("primary"):
                continue
            p, s = rl.get("primary") or {}, rl.get("secondary") or {}
            return {
                "observed_at": _iso(f.stat().st_mtime),
                "five_hour_used_percent": p.get("used_percent"),
                "five_hour_resets_at": _iso(p.get("resets_at")),
                "weekly_used_percent": s.get("used_percent"),
                "weekly_resets_at": _iso(s.get("resets_at")),
                "source": str(f),
            }
    return None


def claude_limits() -> dict | None:
    f = Path.home() / ".claude.json"
    try:
        cache = json.loads(f.read_text(encoding="utf-8")).get("cachedUsageUtilization") or {}
    except (OSError, ValueError):
        return None
    u = cache.get("utilization") or {}
    five, week = u.get("five_hour") or {}, u.get("seven_day") or {}
    if week.get("utilization") is None:
        return None

    def pct(d: dict):
        v = d.get("utilization_precise", d.get("utilization"))
        return float(v) if v is not None else None

    def iso(s: str | None) -> str:
        return s.replace("+00:00", "Z") if s else ""

    fetched = cache.get("fetchedAtMs")
    return {
        "observed_at": _iso(fetched / 1000 if fetched else None),
        "five_hour_used_percent": pct(five),
        "five_hour_resets_at": iso(five.get("resets_at")),
        "weekly_used_percent": pct(week),
        "weekly_resets_at": iso(week.get("resets_at")),
        "locked": bool(five.get("locked_reason") or week.get("locked_reason")),
        "source": str(f),
    }


def _find(obj, key):
    if isinstance(obj, dict):
        if key in obj:
            return obj[key]
        for v in obj.values():
            r = _find(v, key)
            if r is not None:
                return r
    elif isinstance(obj, list):
        for v in obj:
            r = _find(v, key)
            if r is not None:
                return r
    return None


def main() -> int:
    out = {"codex": codex_limits(), "claude": claude_limits()}
    sys.stdout.buffer.write((json.dumps(out, indent=1) + "\n").encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
