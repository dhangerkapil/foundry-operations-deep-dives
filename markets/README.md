# Capital markets package and notebooks (O6 step 1)

Offline, standard-library Python for the nine fictional capital markets cases in
`scenarios.js`, plus four runnable Jupyter notebooks in `../notebooks/`. No Azure,
no network, no account, no customer data. Every number is invented for teaching and
is not a price, quote, benchmark or measurement.

## Layout

| Path | What it does |
|---|---|
| `markets/cases.py` | The nine capital markets cases (key, track, title). Invented operational fixtures live in each track module. |
| `markets/economics.py` | Integer-cent ledgers, cost per correct on-time item, reserved-hour billing, retry headroom, zero-success and hidden-retry negative controls. Cases: surveillance, breaks, research. |
| `markets/security.py` | Policy decisions on the current directory, mock gateway with independent downstream enforcement, audit receipts (request id, user, service principal, policy version, decision, and for market data the synthetic feed id and as-of time, also on cache hits; never content), drafts returned only for the authorized deal, zero writes on deny, cache revalidation. Cases: entitlements, barrier. |
| `markets/quality.py` | Frozen multi-turn dataset with a digest over inputs and answer key, incomplete-evidence hold (missing, extra or malformed turns), deterministic graders, turn vs conversation scoring, retrieval vs generation defects, paired baseline/candidate comparison (discordant pairs, exact sign test), critical overrides, judge calibration and evaluator negative controls. Cases: actions, margin. |
| `markets/local.py` | Placement readiness for a workstation and a disconnected clearing site; never reports a latency it did not measure. Cases: floor, clearing. |
| `markets/grader.py` | Notebook exercise checks: a learner stub reports "not attempted", a wrong answer fails with the reason, a correct one passes. |
| `markets/build_notebooks.py` | Regenerates the four notebooks from source, clean (no outputs). A test fails if a notebook drifts from its source. |
| `markets/run_notebooks.py` | Executes every code cell of each notebook top to bottom in a fresh plain-Python namespace with the notebook folder as working directory, and checks the notebooks are clean (no outputs, no local paths). |
| `markets/test_*.py` | Unit tests for baselines and negative controls; the case register, each case's pass/hold key and its worked figures against `scenarios.js`; notebook cleanliness and execution, including a learner who writes the worked solution (must pass) and one who answers wrongly (must fail). |

## Notebooks

| Notebook | Cases | Exercises |
|---|---|---|
| `01-economics.ipynb` | surveillance, breaks, research | unit cost incl. retries and review; reserved whole-hour billing; retry headroom; zero successes is undefined, never 0 |
| `02-security.ipynb` | entitlements, barrier | delivery channel is part of authorization; session is not entitlement; gateway bypass caught downstream with zero writes |
| `03-quality.ipynb` | actions, margin | deterministic grader; stale retrieval vs stale citation; paired comparison where the candidate improves the average but is held for a critical failure; corrected rerun; judge calibration and negative controls |
| `04-local.ipynb` | floor, clearing | placement checks; missing cache and failed rollback hold; no invented latency |

Each exercise has a learner cell (a stub that returns `None`), a check cell, and a
worked solution cell with assertions. Run as delivered, the stubs report
"not attempted" and the worked solutions must pass, so the notebook runs clean
top to bottom.

## Optional teach-backs · 15 minutes each

Open a working copy of 01–04. Search for **Optional teach-back**. Predict for two minutes, diagnose the planted failure for four, implement and check your repair for six, then explain it for three. These four challenges supplement the original 15. The untouched set leaves 19 learner cells pending. Run the readiness suite on the **original**, not the edited copy: it checks exact regeneration.

| Notebook | Evidence | Reviewer challenge |
| --- | --- | --- |
| 01 · TB-E | Retry budget and time | Prove the next attempt cannot fit. |
| 02 · TB-S | Denial receipts | Substitute a duplicate. Does counting rows catch it? |
| 03 · TB-Q | Points and an action veto | Hold points fixed. Remove human review from one draft. |
| 04 · TB-L | Recovery drill | Reject a claim assembled from incompatible builds. |

If a check stops execution, read the mismatch, edit the learner function and rerun its definition **and** the check. Never edit expected values. To watch the demonstration instead, restore the stub and record the exercise as unattempted.

## Run

From the repository root (Python 3.11+):

```
python -B -m unittest discover -s markets -t . -v
python -B -m markets.run_notebooks
```

After editing `build_notebooks.py`, run `python -B -m markets.build_notebooks` and review the diff.

Optional Jupyter: open `notebooks/` in Jupyter or VS Code and run all cells; the
first cell adds the repository root to `sys.path`. Live Foundry integration is
separate (lead-owned `notebooks/05-foundry.ipynb`) and is never required here.
