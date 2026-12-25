# Package the workshops

Use a repository root with Python 3.11+ available as `python` and Node.js 18+ as `node`. Both workflows select Python 3.11 to test the supported minimum. The build and offline checks use the standard libraries. No package installation, account, credentials or cloud service is needed.

## Build and validate

| Run from the repository root | Expected result |
| --- | --- |
| `python -B release/stage.py` | Build a preview. Report the exact paths still missing from the final set. |
| `python -B release/check.py` | Rebuild the preview and run offline CI against the staged repository. Report any skipped incomplete package suites. |
| `python -B -m unittest discover -s release -v` | Run the packaging tests independently, including incomplete and synthetic complete examples. |
| `python -B release/stage.py --final` | Build the complete package. Missing required files, unsafe inputs or broken links cause a nonzero exit. |
| `python -B release/check.py --final` | Rebuild in final mode and run every offline check. Require exit 0, no skipped package suites and a replay PASS before handing off. |

Use the last command for the release decision. Staging alone checks files and links. The full check also exercises the staged Python tests, export behavior, Node lab commands, all 44 notebooks with live switches off and the Foundry adapter in replay mode. Notebook 05 is checked for clean saved state. The release lead verifies its execution, any separately authorized service evidence and the rendered slides independently.

A failed command blocks delivery. An older build can remain after a failure. Correct the source and rerun the command before using any artifact. Keep edits out of `release/out/`. The builder replaces its own unchanged output and refuses an unrecognized or modified directory. Preserve any local edits before discarding that disposable directory.

## What ships

| Output | Purpose |
| --- | --- |
| `release/out/repo/` and `release/out/repo.zip` | GitHub source with the hub, workshop materials, tests, build tools, release guide, ignore rules and workflows. The archive opens at the repository root. |
| `release/out/site/` | The only Pages artifact. The hub opens at `index.html`. Its Downloads menu opens `downloads.html`, which shares the hub header and links back to each workshop section. |
| `release/out/site/workshops.zip` | Offline source and participant materials with the original hub, code and tests. Extract the whole archive so notebook imports work. Release tooling and workflows stay in the repository package. |

Use a fresh extraction of `repo.zip` for the eventual GitHub repository, including `.gitignore` and `.github/workflows/`. Keep the development checkout, internal planning files, staging receipt and build folders out of that repository. Both ZIPs store entries without compression and use stable entry order, timestamps and permissions. Compare builds using identical source bytes, including line endings.

Only files named in [stage.py](stage.py) or its explicit [advanced inventory](../pathways.js) can ship. A partial preview turns references to missing workshop materials into plain text in the copied Markdown and notebook menu. Rebuild from the full source checkout as those files arrive. New filenames require an explicit change to the lists, documentation and tests.

Review each added file for confidential details, saved outputs and personal information. The checks catch common path, identifier, endpoint and credential formats. They cannot establish that arbitrary text, images or document metadata are safe. Inspect slides, notes, author fields and all synthetic examples before release.

## Final inventory

The core hub, worksheets, references, Python labs, tests and packaging files are required even for a preview. The following additional files are individually included when present. Final mode requires **every entry**.

| Workshop | Notebook | Instructor deck | Facilitator runbook |
| --- | --- | --- | --- |
| Economics | `notebooks/01-economics.ipynb` | `slides/01-economics.pptx` | `runbooks/01-economics.md` |
| Security | `notebooks/02-security.ipynb` | `slides/02-security.pptx` | `runbooks/02-security.md` |
| Quality | `notebooks/03-quality.ipynb` | `slides/03-quality.pptx` | `runbooks/03-quality.md` |
| Local | `notebooks/04-local.ipynb` | `slides/04-local.pptx` | `runbooks/04-local.md` |

[Advanced recovery](../recovery.md) stays at the root and is linked from Plan and Quality on the site. Its R1 and R2 exercises are additional rehearsals. They do not count toward the four facilitator runbooks.

- The fifth notebook is `notebooks/05-foundry.ipynb`. Keep the default offline replay selected, execution counts null and outputs empty in all 44 files. IDs 06–44 use the ordered slug, title and minutes in the inventory. Regenerate neither the advanced notebooks nor the inventory with the orientation builder.
- Under `markets/` require `__init__.py`, `README.md`, `cases.py`, `economics.py`, `security.py`, `quality.py`, `local.py`, `grader.py`, `build_notebooks.py`, `run_notebooks.py`, `test_cases.py`, `test_economics.py`, `test_security.py`, `test_quality.py`, `test_local.py` and `test_notebooks.py`.
- Under `live/` require `__init__.py`, `README.md`, `requirements.txt`, `assess.py` and `test_assess.py`. No service settings or receipts belong in these files.

## Check a project URL

After building, run `python -B -m http.server 8000 --bind localhost --directory release/out` and open `http://localhost:8000/site/`. Check the four workshops, the decision worksheet, the recovery link and Downloads on narrow and wide screens. Download the ZIP and an available notebook. Confirm the hub also works by opening the extracted `index.html` offline. Stop the server with Ctrl+C.

## GitHub handoff

Push and pull request checks only validate locally on a runner. The Pages workflow has no automatic publication trigger. For a separately authorized publication, choose **GitHub Actions** as the Pages source, restrict the **github-pages** environment to the default branch and configure required reviewers where supported. From **Actions** choose **Publish workshop site**, select the default branch and run the workflow. The build requires the full final check. Only its deployment job receives Pages write and identity token permissions.

Confirm the reported Pages URL, repeat the project URL checks and record the approved revision. If checks fail, stop and investigate. To restore a previous site under the same approval process, restore its reviewed sources on the default branch, rerun the final checks and dispatch the workflow again. Local builds never publish anything.
