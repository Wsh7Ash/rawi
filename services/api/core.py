"""Domain logic for the Rawi runnable MVP.

The implementation is intentionally simulation-first and uses only synthetic
data. It is small enough for local tests while preserving the core domain
invariants documented for this repository.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math


PROJECT = json.loads(r'''
{
  "slug": "rawi",
  "title": "Rawi",
  "tagline": "Creator-controlled podcast publishing and cooperative discovery infrastructure.",
  "description": "Creator-controlled podcast publishing, discovery, and cooperative governance platform.",
  "commit": "feat: initialize Rawi creator-owned media hosting MVP",
  "ui": "web",
  "banner": "LOCAL DEMO MEDIA ONLY - COMMUNITY GOVERNANCE SANDBOX",
  "domain": "podcast hosting and cooperative governance",
  "endpoints": [
    "POST /v1/shows",
    "POST /v1/episodes",
    "POST /v1/media/finalize",
    "GET /v1/jobs/{id}",
    "GET /v1/rss/{showSlug}.xml",
    "GET /v1/discovery",
    "POST /v1/proposals/{id}/vote"
  ],
  "tables": [
    "users",
    "creator_profiles",
    "shows",
    "episodes",
    "media_assets",
    "transcode_jobs",
    "rss_feeds",
    "tags",
    "playlists",
    "proposals",
    "votes",
    "moderation_cases",
    "appeal_events",
    "support_transactions_simulated"
  ],
  "roadmap": [
    "ActivityPub discovery adapter",
    "verified RSS validator integration",
    "transcript adapter",
    "storage pinning policy",
    "governance constitution draft",
    "accessibility audit"
  ]
}
''')
SEED = json.loads(r'''
{
  "shows": [
    {
      "id": "show-1",
      "slug": "majlis-tech",
      "title": "Majlis Tech",
      "language": "ar"
    },
    {
      "id": "show-2",
      "slug": "desert-signals",
      "title": "Desert Signals",
      "language": "en"
    }
  ],
  "episodes": [
    {
      "id": "ep-1",
      "show_slug": "majlis-tech",
      "title": "حلقة تجريبية",
      "duration": 12,
      "audio": "demo-tone.wav"
    },
    {
      "id": "ep-2",
      "show_slug": "desert-signals",
      "title": "Pilot",
      "duration": 15,
      "audio": "silence.wav"
    }
  ],
  "votes": [
    {
      "member": "m1",
      "proposal": "prop-1",
      "choice": "yes"
    },
    {
      "member": "m2",
      "proposal": "prop-1",
      "choice": "yes"
    },
    {
      "member": "m3",
      "proposal": "prop-1",
      "choice": "no"
    }
  ]
}
''')


def demo_state():
    return copy.deepcopy(SEED)


def summary():
    state = demo_state()
    counts = {key: len(value) for key, value in state.items() if isinstance(value, list)}
    return {
        "project": PROJECT["title"],
        "slug": PROJECT["slug"],
        "tagline": PROJECT["tagline"],
        "banner": PROJECT["banner"],
        "domain": PROJECT["domain"],
        "counts": counts,
        "endpoints": PROJECT["endpoints"],
        "synthetic": True,
    }


import html


def validate_upload(filename, size_bytes, content_type):
    allowed = {"audio/wav", "audio/mpeg", "audio/mp4"}
    if content_type not in allowed:
        raise ValueError("unsupported media type")
    if size_bytes > 25 * 1024 * 1024:
        raise ValueError("demo upload size limit exceeded")
    if "/" in filename or "\\" in filename:
        raise ValueError("filename must not contain path separators")
    return True


def generate_rss(show, episodes):
    items = []
    for episode in episodes:
        if episode["show_slug"] == show["slug"]:
            items.append(f"<item><title>{html.escape(episode['title'])}</title><enclosure url=\"https://example.local/{html.escape(episode['audio'])}\" type=\"audio/wav\" /></item>")
    return f"<?xml version=\"1.0\" encoding=\"UTF-8\"?><rss version=\"2.0\"><channel><title>{html.escape(show['title'])}</title>{''.join(items)}</channel></rss>"


def vote_result(votes, proposal):
    latest = {vote["member"]: vote["choice"] for vote in votes if vote["proposal"] == proposal}
    yes = sum(1 for choice in latest.values() if choice == "yes")
    return {"members": len(latest), "yes": yes, "passed": yes > len(latest) / 2}


def transcode_job(asset_id):
    return {"asset_id": asset_id, "status": "complete", "renditions": ["demo-64k.mp3"], "waveform_points": [0, 1, 0, -1, 0]}


def run_demo(payload=None):
    show = SEED["shows"][0]
    return {"rss": generate_rss(show, SEED["episodes"]), "vote": vote_result(SEED["votes"], "prop-1"), "job": transcode_job("asset-demo-1")}


def handle_endpoint(path, method, payload=None):
    if path in ('/health', '/ready'):
        return {"status": "ok", "project": PROJECT["slug"], "synthetic": True}
    if path in ('/api/v1/summary', '/v1/summary'):
        return summary()
    if path in ('/api/v1/samples', '/v1/samples'):
        return demo_state()
    if path in ('/api/v1/demo/run', '/v1/demo/run'):
        return run_demo(payload or {})
    return {
        "status": "mock-adapter",
        "message": "Endpoint is documented for the MVP contract and returns synthetic demo data.",
        "path": path,
        "method": method,
        "project": PROJECT["slug"],
        "payload": payload or {},
    }
