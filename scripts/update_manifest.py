"""Point bucket/tasklumen.json at the newest Tasklumen release.

Both zips are downloaded and hashed, and each result has to match the SHA256SUMS.txt of the release.
Nothing is written when any check fails. Standard library only.

A stable version is taken if there is one. Until then, the newest beta version is.
"""

import hashlib
import json
import os
import re
import sys
import urllib.request
from pathlib import Path

APP_REPO = "solvaris-studio/tasklumen"
MANIFEST = Path(__file__).resolve().parent.parent / "bucket" / "tasklumen.json"
ZIPS = {"64bit": "tasklumen-portable-x64.zip", "arm64": "tasklumen-portable-arm64.zip"}
VERSION = re.compile(r"(\d+)\.(\d+)\.(\d+)(?:-beta\.(\d+))?")


def fetch(url, token=None):
    headers = {"User-Agent": "scoop-tasklumen-updater"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=120)


def place(version):
    """For comparing: 1.0.0-beta.2 < 1.0.0-beta.10 < 1.0.0 < 1.0.1. None if it is no version."""
    match = VERSION.fullmatch(version)
    if not match:
        return None
    major, minor, patch, beta = match.groups()
    return (int(major), int(minor), int(patch), beta is None, int(beta or 0))


def newest(releases):
    """The version to offer. Tags such as "stable" hold files for updates and are no version."""
    versions = [
        release["tag_name"][1:]
        for release in releases
        if not release["draft"] and release["tag_name"].startswith("v") and place(release["tag_name"][1:])
    ]
    stable = [version for version in versions if place(version)[3]]
    if not versions:
        raise SystemExit(f"{APP_REPO} has no release with a version")
    return max(stable or versions, key=place)


def listed_hash(sums, name):
    """The hash that SHA256SUMS.txt gives for exactly this file name."""
    found = []
    for line in sums.splitlines():
        parts = line.split()
        if len(parts) == 2 and parts[1].lstrip("*") == name:
            found.append(parts[0].lower())
    if len(found) != 1 or not re.fullmatch(r"[0-9a-f]{64}", found[0]):
        raise SystemExit(f"SHA256SUMS.txt has no single valid line for {name}")
    return found[0]


def download(url, to):
    """Saves the file and returns its SHA-256."""
    digest = hashlib.sha256()
    with fetch(url) as response, open(to, "wb") as file:
        while chunk := response.read(1 << 20):
            digest.update(chunk)
            file.write(chunk)
    return digest.hexdigest()


def edited(text, version, hashes):
    """The manifest for this version. Only values change, so the rest stays byte for byte."""
    manifest = json.loads(text)
    expected = json.loads(text)
    changes = [(manifest["version"], version)]
    expected["version"] = version
    for arch, name in ZIPS.items():
        old = manifest["architecture"][arch]
        new = {"url": f"https://github.com/{APP_REPO}/releases/download/v{version}/{name}", "hash": hashes[arch]}
        changes += [(old["url"], new["url"]), (old["hash"], new["hash"])]
        expected["architecture"][arch] = new
    for old, new in changes:
        if text.count(json.dumps(old)) != 1:
            raise SystemExit(f"{old!r} is not exactly once in the manifest")
        text = text.replace(json.dumps(old), json.dumps(new))
    if json.loads(text) != expected:
        raise SystemExit("The edited manifest is not what was expected; nothing was written")
    return text


def output(**values):
    """Hand values to the next workflow steps (printed when run locally)."""
    lines = "".join(f"{key}={value}\n" for key, value in values.items())
    print(lines, end="")
    if path := os.environ.get("GITHUB_OUTPUT"):
        with open(path, "a", encoding="utf-8") as handle:
            handle.write(lines)


def main():
    folder = Path(sys.argv[1])
    folder.mkdir(parents=True)
    text = MANIFEST.read_text(encoding="utf-8")
    current = json.loads(text)["version"]

    api = f"https://api.github.com/repos/{APP_REPO}/releases?per_page=100"
    with fetch(api, os.environ.get("GH_TOKEN")) as response:
        version = newest(json.load(response))
    if place(version) <= place(current):
        print(f"The manifest has {current}, the newest release is {version}: nothing to do.")
        output(changed="false")
        return

    base = f"https://github.com/{APP_REPO}/releases/download/v{version}"
    with fetch(f"{base}/SHA256SUMS.txt") as response:
        sums = response.read().decode("utf-8-sig")
    hashes = {}
    for arch, name in ZIPS.items():
        hashes[arch] = listed_hash(sums, name)
        actual = download(f"{base}/{name}", folder / name)
        if actual != hashes[arch]:
            raise SystemExit(f"Hash mismatch for {name}: SHA256SUMS.txt {hashes[arch]}, download {actual}")

    MANIFEST.write_bytes(edited(text, version, hashes).encode("utf-8"))
    output(changed="true", version=version, x64=hashes["64bit"], arm64=hashes["arm64"])


if __name__ == "__main__":
    sys.exit(main())
