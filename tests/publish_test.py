#!/usr/bin/env python3
"""Test of ci/publish.sh with a local repository as origin: python3 tests/publish_test.py"""
import json
import os
import shutil
import subprocess
import tempfile

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

with tempfile.TemporaryDirectory() as tmp:
    origin, work, pkg = (os.path.join(tmp, n) for n in ("origin.git", "work", "package"))
    env = dict(os.environ, REPO_NAME="Rulla", SUMMARY="S", GITHUB_REPOSITORY="o/rulla", RUNNER_TEMP=tmp, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.org",
               GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.org")

    def git(*a, at=work): return subprocess.run(["git", "-C", at, *a], check=True, capture_output=True, text=True, env=env).stdout

    subprocess.run(["git", "init", "-q", "--bare", "-b", "main", origin], check=True)
    subprocess.run(["git", "clone", "-q", origin, work], check=True, capture_output=True)
    shutil.copytree(os.path.join(HERE, "ci"), os.path.join(work, "ci"), ignore=shutil.ignore_patterns("__pycache__"))
    for name in ("README.md", "CHANGELOG.md", "icon.png"):
        with open(os.path.join(work, name), "w") as f: f.write("first\n")
    with open(os.path.join(work, "spappstore.json"), "w") as f: f.write('{"format": 1, "name": "Rulla", "discoverable": false, "apps": []}')
    git("add", "-A")
    git("commit", "-qm", "first")
    git("push", "-q", "origin", "HEAD:main")
    os.mkdir(pkg)

    def release(n, pre):
        for f in os.listdir(pkg): os.remove(os.path.join(pkg, f))
        with open(os.path.join(pkg, "Rulla_v0.%d.vbf" % n), "w") as f: f.write("vbf_version = %d" % n)
        with open(os.path.join(pkg, "1.conf"), "w") as f: f.write("PackageID = 0xF8\nApplicationName = Rulla\nVersion = %d\nVersionName = 0.%d\n" % (n, n))
        git("checkout", "-q", "--detach", "origin/main")
        subprocess.run(["bash", os.path.join(work, "ci", "publish.sh"), pkg, "true" if pre else "false"], cwd=work, check=True, capture_output=True,
                       env=dict(env, GITHUB_REF_NAME="v0.%d" % n))

    def versions(branch):
        apps = json.loads(git("show", branch + ":spappstore.json", at=origin))["apps"]
        return [apps[0]["version"]] + [v["version"] for v in apps[0].get("versions", [])] if apps else []

    release(1, False)
    assert versions("main") == ["0.1"] and "beta" not in git("branch", at=origin)      # no pre-release yet: no branch
    release(2, True)
    assert (versions("main"), versions("beta")) == (["0.1"], ["0.2", "0.1"])
    release(2, False)                                                                  # published by hand
    assert (versions("main"), versions("beta")) == (["0.2", "0.1"], ["0.2", "0.1"])
    release(4, True)
    release(3, False)                                                                  # beta has a higher one: it stays
    assert (versions("main")[0], versions("beta")[0]) == ("0.3", "0.4")
print("ok")
