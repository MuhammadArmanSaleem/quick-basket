# Phase 2 real-provider evaluations

**Pending**: no real embedding, model or Qdrant Cloud run has been performed. Offline tests are not a substitute for required live scores.

- E1 target: 17/20
- E2 target: 9/10 (no invented answers)
- E3 target: 10/10

After configuring private `.env` and rebuilding the index, run `uv run python -m evals.run_phase2`. The runner uses isolated fictional SQLite state and writes measured results here.
