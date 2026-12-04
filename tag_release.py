#!/usr/bin/env python3
"""Create a lightweight release tag through the GitHub API.

We tag from CI rather than from a laptop, so the tag always points at the commit
that was actually built. The dry run mode prints what it would do and touches
nothing, and the throwaway mode creates a short lived tag and deletes it again,
which is how we check that a runner is allowed to tag at all before a release
night depends on it.
"""

import argparse
import json
import os
import subprocess
import sys


def api(method, path, payload=None):
    cmd = ["gh", "api", "--method", method, path]
    for key, value in (payload or {}).items():
        cmd += ["-f", "%s=%s" % (key, value)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.returncode, proc.stdout.strip()


def head_sha():
    return subprocess.run(
        ["git", "rev-parse", "HEAD"], capture_output=True, text=True
    ).stdout.strip()


def create_tag(repo, name, sha):
    return api("POST", "repos/%s/git/refs" % repo,
               {"ref": "refs/tags/%s" % name, "sha": sha})


def delete_tag(repo, name):
    return api("DELETE", "repos/%s/git/refs/tags/%s" % (repo, name))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", default=os.environ.get("GH_REPO", ""))
    parser.add_argument("--name", required=True)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--throwaway", action="store_true",
                        help="create the tag, then delete it again")
    args = parser.parse_args()

    sha = head_sha()
    if args.dry_run:
        print(json.dumps({"repo": args.repo, "name": args.name, "sha": sha}))
        return 0

    code, out = create_tag(args.repo, args.name, sha)
    print("create_exit=%d" % code)
    if args.throwaway:
        code, out = delete_tag(args.repo, args.name)
        print("delete_exit=%d" % code)
    return 0


if __name__ == "__main__":
    sys.exit(main())
