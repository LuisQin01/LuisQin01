#!/usr/bin/env python3
"""Copy the repository owner's public GitHub location into README text."""

import argparse
import base64
import binascii
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


API_ROOT = "https://api.github.com"
START = "<!-- PROFILE_LOCATION:START -->"
END = "<!-- PROFILE_LOCATION:END -->"


class SyncError(Exception):
    """A failed sync; the next scheduled run can try again."""


class APIError(SyncError):
    def __init__(self, message, status=None):
        super().__init__(message)
        self.status = status


class NoRedirect(urllib.request.HTTPRedirectHandler):
    # Never forward the token to a redirect destination.
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class GitHubClient:
    def __init__(self, token="", opener=None):
        self.token = token
        self.opener = opener or urllib.request.build_opener(NoRedirect())

    def request(self, method, path, payload=None):
        if not path.startswith("/") or path.startswith("//"):
            raise SyncError("Expected a GitHub API path.")
        if method != "GET" and not self.token:
            raise SyncError("GH_TOKEN is required to update README.")
        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "github-profile-location-sync",
            "X-GitHub-Api-Version": "2026-03-10",
        }
        if self.token:
            headers["Authorization"] = "Bearer " + self.token
        body = None
        if payload is not None:
            body = json.dumps(payload).encode("utf-8")
            headers["Content-Type"] = "application/json"
        request = urllib.request.Request(
            API_ROOT + path, data=body, headers=headers, method=method
        )
        try:
            with self.opener.open(request, timeout=30) as response:
                result = json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raise APIError(
                f"GitHub API {method} failed (HTTP {exc.code}).", exc.code
            ) from None
        except (urllib.error.URLError, TimeoutError, OSError):
            detail = (
                " Update outcome is unknown; the next run will read README again."
                if method != "GET" else " README was not updated."
            )
            raise APIError("GitHub API request failed or timed out." + detail) from None
        except (ValueError, UnicodeError):
            raise APIError("GitHub API returned an invalid JSON response.") from None
        if not isinstance(result, dict):
            raise APIError("GitHub API returned an unexpected response.")
        return result


def profile_location(profile, owner):
    """Distinguish an intentionally cleared location from an invalid response."""
    if not isinstance(profile, dict):
        raise SyncError("Expected a GitHub user object.")
    login = profile.get("login")
    if not isinstance(login, str) or login.casefold() != owner.casefold():
        raise SyncError("GitHub user response does not match the repository owner.")
    if "location" not in profile:
        raise SyncError("GitHub user response is missing the location field.")
    location = profile["location"]
    if location is None:
        return ""
    if not isinstance(location, str):
        raise SyncError("GitHub location must be text or null.")
    return location.strip()


def replace_location(readme, location):
    """Replace only one explicitly marked region, including its separator."""
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise SyncError("README must contain exactly one pair of location markers.")
    first = readme.index(START) + len(START)
    last = readme.index(END)
    if last < first:
        raise SyncError("README location markers are out of order.")
    text = " · 📍 " + html.escape(location, quote=False) if location else ""
    return readme[:first] + text + readme[last:]


def decode_readme(file):
    if not isinstance(file, dict) or file.get("type") != "file":
        raise SyncError("Expected a README file response.")
    if file.get("encoding") != "base64":
        raise SyncError("README response is not base64 encoded.")
    content, sha = file.get("content"), file.get("sha")
    if not isinstance(content, str) or not isinstance(sha, str) or not sha:
        raise SyncError("README response is missing its contents or SHA.")
    try:
        text = base64.b64decode("".join(content.split()), validate=True).decode("utf-8")
    except (ValueError, UnicodeError, binascii.Error):
        raise SyncError("README contents are not valid base64 UTF-8 text.") from None
    return text, sha


def sync(client, repository, branch, dry_run=False):
    if not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", repository):
        raise SyncError("GITHUB_REPOSITORY must be owner/repository.")
    if not branch or any(ord(char) < 32 for char in branch):
        raise SyncError("PROFILE_BRANCH must be a nonempty branch name.")
    owner = repository.split("/", 1)[0]
    location = profile_location(client.request("GET", "/users/" + owner), owner)
    path = f"/repos/{repository}/contents/README.md"
    read_path = path + "?" + urllib.parse.urlencode({"ref": branch})
    for attempt in range(2):
        original, sha = decode_readme(client.request("GET", read_path))
        updated = replace_location(original, location)
        if updated == original:
            return "unchanged"
        if dry_run:
            return "would-update"
        payload = {
            "message": "chore: sync profile location",
            "content": base64.b64encode(updated.encode("utf-8")).decode("ascii"),
            "sha": sha,
            "branch": branch,
        }
        try:
            client.request("PUT", path, payload)
        except APIError as exc:
            # A confirmed conflict is safe to retry after reading the latest file.
            # Timeouts and other uncertain write outcomes are never retried here.
            if exc.status == 409 and attempt == 0:
                continue
            raise
        return "updated"
    raise SyncError("README could not be updated after a concurrent edit.")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dry-run", action="store_true", help="read and compare without writing")
    args = parser.parse_args(argv)
    try:
        status = sync(
            GitHubClient(os.environ.get("GH_TOKEN", "")),
            os.environ.get("GITHUB_REPOSITORY", "LuisQin01/LuisQin01"),
            os.environ.get("PROFILE_BRANCH", "main"),
            args.dry_run,
        )
    except SyncError as exc:
        print(f"Location sync failed: {exc}", file=sys.stderr)
        return 1
    print({
        "unchanged": "Profile location already matches README; no commit needed.",
        "would-update": "Dry run: README location would be updated.",
        "updated": "README location updated successfully.",
    }[status])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
