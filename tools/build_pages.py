#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build dynamic profile assets (hero.webp + stats-lite.svg) for GitHub Pages.

Stdlib only. Designed to run in GitHub Actions and publish via actions/deploy-pages
without creating commits or extra branches.
"""
import argparse
import base64
import json
import os
import shutil
import sys
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
sys.path.insert(0, str(TOOLS))

import cards  # noqa: E402
import stat_playback  # noqa: E402
from content import HERO_MOTTO  # noqa: E402

TZ = timezone(timedelta(hours=8))
FONT_PATH = TOOLS / "fonts" / "wenkai-medium.b64"
ASSETS_DIR = ROOT / "assets"
PLAYBACK_DIR = ASSETS_DIR / "playback"


def hero_phase(now=None):
    h = (now or datetime.now(TZ)).astimezone(TZ).hour
    if 5 <= h < 8:
        return "dawn"
    if 8 <= h < 17:
        return "day"
    if 17 <= h < 20:
        return "dusk"
    return "night"


def _get(url, *, token=None, binary=False):
    headers = {"User-Agent": "huanfiy-profile-pages/1.0"}
    if not binary:
        headers["Accept"] = "application/vnd.github+json"
        if token:
            headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = resp.read()
    return data if binary else json.loads(data)


def fetch_stats(user="Huanfiy", token=None, now=None):
    api = "https://api.github.com"
    profile = _get(f"{api}/users/{user}", token=token)
    repos = _get(f"{api}/users/{user}/repos?per_page=100&type=owner", token=token)
    stars = sum(r["stargazers_count"] for r in repos if not r.get("private"))

    now_utc = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    created = datetime.strptime(
        profile["created_at"], "%Y-%m-%dT%H:%M:%SZ"
    ).replace(tzinfo=timezone.utc)
    years = max(1, int((now_utc - created).days // 365))

    avatar_url = profile["avatar_url"]
    sep = "&" if "?" in avatar_url else "?"
    avatar_b64 = base64.b64encode(
        _get(f"{avatar_url}{sep}s=120", binary=True)
    ).decode()

    return {
        "login": user,
        "name": profile.get("name") or user,
        "motto": HERO_MOTTO,
        "avatar_b64": avatar_b64,
        "repos": profile["public_repos"],
        "stars": stars,
        "followers": profile["followers"],
        "years": years,
        "updated": now_utc.astimezone(TZ).strftime("%Y-%m-%d %H:%M"),
    }


def copy_static_assets(out):
    assets_out = out / "assets"
    playback_out = assets_out / "playback"
    playback_out.mkdir(parents=True, exist_ok=True)
    count = 0
    for src in sorted(ASSETS_DIR.glob("*.svg")):
        shutil.copyfile(src, assets_out / src.name)
        count += 1
    for src in sorted(PLAYBACK_DIR.glob("*.webp")):
        if src.name.startswith("hero-") or src.name == "fallback-art.webp":
            continue
        shutil.copyfile(src, playback_out / src.name)
        count += 1
    return count


def build_site(out_dir, *, user="Huanfiy", token=None, now=None, stats=None):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)

    phase = hero_phase(now)
    shutil.copyfile(PLAYBACK_DIR / f"hero-{phase}.webp", out / "hero.webp")
    copy_static_assets(out)

    data = stats if stats is not None else fetch_stats(user, token=token, now=now)
    font_b64 = FONT_PATH.read_text(encoding="utf-8").strip()
    tiles = stat_playback.load_tiles(PLAYBACK_DIR)
    lite = stat_playback.optimize(cards.build_stats(data, font_b64), tiles)
    (out / "stats-lite.svg").write_text(lite, encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    return phase, data


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default="_site", help="output directory for Pages artifact")
    ap.add_argument("--user", default="Huanfiy", help="GitHub username")
    args = ap.parse_args()

    phase, data = build_site(
        args.out,
        user=args.user,
        token=os.environ.get("GITHUB_TOKEN") or None,
    )
    print(
        f"built Pages site in {args.out}: hero={phase}, "
        f"repos={data['repos']}, stars={data['stars']}, "
        f"followers={data['followers']}, updated={data['updated']}"
    )


if __name__ == "__main__":
    main()
