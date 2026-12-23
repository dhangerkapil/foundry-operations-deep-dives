"""Run the offline CI sequence against the exact repository staged for distribution."""

import os
import subprocess
import sys

if __package__:
    from . import stage
else:
    import stage


def main():
    if not __debug__:
        raise RuntimeError('Assertions disabled')
    missing = set(stage.main())
    folder = stage.ROOT / "release" / "out"
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1")
    for key in ("FSI_ENDPOINT", "FSI_SUBSCRIPTION"):
        env.pop(key, None)

    def run(*cmd):
        print("+", " ".join(cmd), flush=True)
        subprocess.run(cmd, cwd=folder / "repo", check=True, env=env)

    python = (sys.executable, "-B")
    tests = (*python, "-m", "unittest")
    markets = not missing.intersection(stage.MARKETS | (stage.NOTEBOOKS - {"notebooks/05-foundry.ipynb"}))
    live = markets and not missing.intersection(stage.LIVE)
    if live:
        run(*tests, "discover", "-v")
    else:
        # A preview may contain only part of an optional package.
        modules = sorted(name[:-3] for name in stage.CORE if name.startswith("test_"))
        run(*tests, "-v", *modules)
        if markets:
            run(*tests, "discover", "-s", "markets", "-t", ".", "-v")
    run(*python, "check_export.py")
    run("node", "verify.cjs")
    if markets:
        names = sorted(path.split("/")[1] for path in stage.NOTEBOOKS - missing)
        run(*python, "-m", "markets.run_notebooks", *names)
    else:
        print("Preview skips incomplete markets notebook suite.")
    if live:
        run(*python, "-m", "live.assess")
    else:
        print("Preview skips incomplete Foundry replay dependencies.")
    run(*tests, "discover", "-s", "release", "-v")
    stage.verify_disposable(folder)
    print("Offline checks passed. No hosted actions or live inference were run.")


if __name__ == "__main__":
    main()
