## Codex Overlay

This is the Codex-specific overlay appended by `desloppify update-skill codex`.

1. Prefer first-class batch runs: `desloppify review --run-batches --runner codex --parallel --scan-after-import`. The command launches one isolated Codex subprocess per selected batch; its default concurrency is three (`--max-parallel-batches 3`).
2. The command writes immutable packet snapshots under `.desloppify/review_packets/holistic_packet_*.json`; use those for reproducible retries.
3. Keep reviewer input scoped to the immutable packet and the source files named in each batch.
4. If a batch fails, retry only that slice with `desloppify review --run-batches --packet <packet.json> --only-batches <idxs>`.
5. Manual override is safety-scoped: you cannot combine it with `--allow-partial`, and provisional manual scores expire on the next `scan` unless replaced by trusted internal or attested-external imports.
6. If `--prepare --dimensions ...` is followed by `--run-batches` without `--dimensions`, the runner reuses the prepared dimension scope from `query.json`; pass `--dimensions` again to choose a different scope.

### Subprocess policy

Do not add nested agent instructions to review or triage prompts. The first-class batch runner above already isolates packet slices, supports bounded parallel subprocess execution, preserves retry artifacts, and keeps execution guardrails outside the model prompt. If a batch fails, retry the failed batch from its immutable packet; do not regroup batches or launch an unbounded wave of subprocesses.

### Sandbox

Codex batch runs default to `-s workspace-write`. On hosts where that sandbox cannot run, such as WSL1 systems without the needed Linux namespace support, set `DESLOPPIFY_CODEX_SANDBOX=danger-full-access` in an externally sandboxed environment before running review batches. Supported values are `read-only`, `workspace-write`, and `danger-full-access`; invalid values fall back to `workspace-write`.

### Triage workflow

Prefer automated triage: `desloppify plan triage --run-stages --runner codex`

Options: `--only-stages observe,reflect` (subset), `--dry-run` (prompts only), `--stage-timeout-seconds N` (per-stage).

Run artifacts go to `.desloppify/triage_runs/<timestamp>/` — each run gets its own directory with `run.log` (live timestamped events), `run_summary.json`, per-stage `prompts/`, `output/`, and `logs/`. Check `run.log` to diagnose stalls or failures. Re-running resumes from the last confirmed stage.

If automated triage stalls, check `run.log` for the last event, then use `desloppify plan triage --stage-prompt <stage>` to get the full prompt with gate rules.

<!-- desloppify-overlay: codex -->
<!-- desloppify-end -->
