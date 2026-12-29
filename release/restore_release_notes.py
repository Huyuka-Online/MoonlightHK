#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""One-time description-only repair. No build, tag, or asset writes."""
import json
import os
import subprocess
from pathlib import Path
from render_release_notes import render

ROOT = Path(__file__).resolve().parent
REPO = "Huyuka-Online/MoonlightHK"
assert os.environ["GITHUB_REPOSITORY"] == REPO
assert os.environ["GITHUB_REF"] == "refs/heads/artemis-android-integration"

def api(path, body=None):
    cmd = ["gh", "api", f"repos/{REPO}/{path}"]
    if body is not None:
        cmd += ["--method", "PATCH", "--input", "-"]
    return json.loads(subprocess.run(cmd, input=None if body is None else json.dumps(body),
                          text=True, capture_output=True, check=True).stdout)

def identity(obj):
    return {k: obj[k] for k in ("id", "tag_name", "name", "draft", "prerelease")}

def assets(obj):
    return sorted([{k: a.get(k) for k in ("id", "name", "size", "digest", "state")} for a in obj["assets"]],
                  key=lambda a: a["name"])

records = json.loads((ROOT / "notes-repair-manifest.json").read_text(encoding="utf-8"))
assert len(records) == 10 and {r["tag"] for r in records} == {*(f"test-{i}" for i in range(1, 9)), "v0.5.6", "v0.6.0"}
latest = api("releases/latest")["tag_name"]
assert latest == "v0.6.0", "Latest stable changed since repair was planned"
prepared = []
# Preflight ALL releases before changing any metadata.
for record in records:
    tag, version, sha = (record[k] for k in ("tag", "version", "sha"))
    current = api("releases/tags/" + tag)
    expected = {k: record[k] for k in ("id", "name", "draft", "prerelease")}
    expected["tag_name"] = tag
    assert identity(current) == expected, f"{tag}: release identity changed"
    assert assets(current) == sorted(record["assets"], key=lambda a: a["name"]), f"{tag}: assets changed"
    assert api("commits/" + tag)["sha"] == sha, f"{tag}: tag moved"
    content = (ROOT / "notes" / (version + ".md")).read_text(encoding="utf-8")
    new_body = render(REPO, tag, version, sha, [a["name"] for a in current["assets"]], content)
    assert current["body"] in (record["body"], new_body), f"{tag}: description changed; refusing to overwrite"
    prepared.append((record, expected, new_body))

for record, expected, body in prepared:
    tag = record["tag"]
    current = api("releases/tags/" + tag)
    assert identity(current) == expected and assets(current) == sorted(record["assets"], key=lambda a: a["name"])
    assert current["body"] in (record["body"], body), f"{tag}: concurrent description change"
    if current["body"] != body:
        api("releases/" + str(record["id"]), {"body": body})
    after = api("releases/tags/" + tag)
    assert after["body"] == body and identity(after) == expected
    assert assets(after) == assets(current), f"{tag}: asset metadata changed"
    assert api("commits/" + tag)["sha"] == record["sha"]
    assert api("releases/latest")["tag_name"] == latest, "Latest stable changed"
    print(f"Verified description-only update: {tag}; {len(after['assets'])} original assets preserved", flush=True)

print("All release descriptions verified; tags, assets, channels and Latest stable unchanged.")
