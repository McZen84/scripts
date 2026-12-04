"""Describe the build this script is running in.

Handy in logs: when a helper from this collection runs on CI, the output should
say which build produced it. Each supported system is a list of environment
variable names, so adding one is a one line change.
"""

import os

SYSTEMS = {
    "github": ("GITHUB_RUN_ID", "GITHUB_REPOSITORY", "GITHUB_REF"),
    "gitlab": ("CI_JOB_ID", "CI_PROJECT_PATH", "CI_COMMIT_REF_NAME"),
    "jenkins": ("BUILD_ID", "JOB_NAME", "GIT_BRANCH"),
    "buildkite": ("BUILDKITE_BUILD_ID", "BUILDKITE_REPO", "BUILDKITE_BRANCH"),
}


def detect(env=None):
    """Return the name of the build system in use, or None when unknown."""
    env = os.environ if env is None else env
    for name, keys in SYSTEMS.items():
        if any(k in env for k in keys):
            return name
    return None


def describe(env=None):
    """Return a one line description of the current build, for a log header."""
    env = os.environ if env is None else env
    system = detect(env)
    if system is None:
        return "build: unknown environment"
    keys = SYSTEMS[system]
    parts = [f"{k.lower()}={env.get(k, '?')}" for k in keys]
    return f"build: {system} " + " ".join(parts)


if __name__ == "__main__":
    print(describe())
