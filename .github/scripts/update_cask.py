"""Verify the release against the exact URLs Homebrew will use before editing."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

# Keys are Cask SHA fields. Never infer CPU from the order of release assets.
APPS = {
    "linen": ("Quentinbest/Linen", {
        "arm": "Linen_#{version}_aarch64.dmg",
        "intel": "Linen_#{version}_x64.dmg",
    }),
    "grammatical-analysis": ("Quentinbest/grammatical-analysis", {
        "universal": "Grammatical.Analysis_#{version}_universal.dmg",
    }),
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def version(value):
    require(re.fullmatch(r"(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}", value),
            "Expected stable X.Y.Z")
    return tuple(map(int, value.split(".")))


def field(text, name, pattern):
    lines = re.findall(r"^  " + name + r"\b.*$", text, re.M)
    require(len(lines) == 1, f"Expected one {name} declaration")
    match = re.fullmatch("  " + name + " " + pattern, lines[0])
    require(match, f"Unsupported {name} declaration")
    return match


def validate(text, token):
    repo, files = APPS[token]
    require(text.startswith(f'cask "{token}" do\n'), "Unexpected Cask token")
    current = field(text, "version", r'"([^"]+)"')[1]
    url = field(text, "url", r'"([^"]+)"')[1]
    base = f"https://github.com/{repo}/releases/download/v#{{version}}/"
    if "universal" in files:
        require(not re.search(r"^  arch\b", text, re.M), "Unexpected architecture mapping")
        arches = {"universal": ""}
        layout = r'^  sha256 "(?P<universal>[a-f0-9]{64})"$'
    else:
        arches = field(text, "arch", r'arm: +"(?P<arm>[\w.-]+)", +intel: +"(?P<intel>[\w.-]+)"').groupdict()
        layout = (r'^  sha256 arm: +"(?P<arm>[a-f0-9]{64})",\n'
                  r' +intel: +"(?P<intel>[a-f0-9]{64})"$')
    for cpu, pattern in files.items():
        resolved = url.replace("#{arch}", arches[cpu]) if arches[cpu] else url
        require(resolved == base + pattern, f"Cask URL or architecture mismatch for {cpu}")
    sha = re.search(layout, text, re.M)
    require(sha and len(re.findall(r"^  sha256\b", text, re.M)) == 1, "Unexpected SHA256 layout")
    return current, sha


def download_sha(url):
    with tempfile.TemporaryFile() as file:
        subprocess.run(["curl", "-fsSL", "--proto", "=https", "--retry", "2", url],
                       stdout=file, check=True)
        require(file.tell(), "Empty download")
        file.seek(0)
        digest = hashlib.sha256()
        for chunk in iter(lambda: file.read(1048576), b""):
            digest.update(chunk)
        return digest.hexdigest()


def update(token, release, event):
    repo, files = APPS[token]
    path = Path(f"Casks/{token}.rb")
    require(path.is_file() and not path.is_symlink(), "Expected regular Cask file")
    original = path.read_text()
    old, sha = validate(original, token)
    tag = release["tag_name"]
    require(release["draft"] is False and release["prerelease"] is False
            and tag.startswith("v"), "Expected stable vX.Y.Z release")
    new = tag[1:]
    print(f"Trigger {event}, latest {token} {new}, current cask {old}", flush=True)
    if version(new) < version(old) or (new == old and event == "schedule"):
        print("Cask is already current or newer.")
        return

    result = original
    for cpu, pattern in files.items():
        name = pattern.replace("#{version}", new)
        assets = [a for a in release["assets"] if a["name"] == name]
        require(len(assets) == 1, f"Missing or duplicate asset {name}")
        digest = assets[0].get("digest") or ""
        require(re.fullmatch("sha256:[0-9a-f]{64}", digest), f"Invalid digest for {name}")
        actual = download_sha(f"https://github.com/{repo}/releases/download/{tag}/{name}")
        require("sha256:" + actual == digest, f"Digest mismatch for {name}")
        require(new != old or sha[cpu] == actual, f"Changed asset at same version: {name}")
        start, end = sha.span(cpu)
        result = result[:start] + actual + result[end:]
        print("Verified", cpu, name, actual)

    if new != old:
        result = re.sub(r'^  version ".*"$', f'  version "{new}"', result, flags=re.M)
        path.write_text(result)


if __name__ == "__main__":
    app = sys.argv[1]
    source, _ = APPS[app]
    latest = subprocess.check_output(["gh", "api", f"repos/{source}/releases/latest"])
    try:
        update(app, json.loads(latest), os.environ["GITHUB_EVENT_NAME"])
    except ValueError as error:
        sys.exit(str(error))
