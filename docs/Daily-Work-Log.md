# PolicyDesk – 26-Day Work Log

## Day 1 – Work Done

- Created the Python virtual environment (`.venv`) and installed project dependencies.
- Seeded the demo data (5 demo users and 8 policy documents).
- Trained and promoted the ticket triage model.
- Installed frontend packages and built the web app (`web/dist/`).
- Started the PolicyDesk app and verified the question _"What is the limit for vendor payments?"_ for both `asha@acme.example` (`not_found`, no finance access) and `farid@acme.example` (`answered` with citation from _Vendor Payment Controls_).
- Ran and passed all tests (`136 passed`), linting, type checks, evaluation gate, traceability, secret scan, and UI checks.
- Initialized Git, created the `policydesk` GitHub repository, committed (`Day 1`), and pushed to `main`.

## Day 2 – Work Done

- Rewrote `docs/MRD.md` in plain English covering problem, target users, alternatives, intent, success measures, stop conditions, failure risks, and interview questions, with every number explicitly marked as `MEASURED` or `ASSUMED`.
- Updated `AGENTS.md` by adding a new Design rule requiring automated tenant/department isolation tests for any new endpoint or query, while keeping all Security rules intact.
- Performed the "Break it on purpose" comparison (vague praise vs. 5 failure reasons with cheap tests) and ran all repository verification checks.

## Day 3 – Work Done

- Reviewed `docs/MRD.md` and `docs/PRD.md` without modifying any code.
- Rewrote the Main user story and two functional requirements (`FR-01` and `FR-03`) in `docs/PRD.md` in plain words while preserving all requirement IDs.
- Audited all 15 functional requirements (`FR-01`–`FR-15`) for testability, expected inputs/outputs, and missing negative test cases (wrong user, repeat request, service down).
- Ran `python -m scripts.trace_matrix` (`57 requirements, 50 with automated tests, 7 proven another way`, `missing tests: none`).
- Executed the "Break it on purpose" check by temporarily adding `FR-16` to `docs/PRD.md`, confirming `trace_matrix` exited with code `1` (`missing tests: FR-16`), and removing `FR-16` afterward.
- Implemented 14 new negative tests across `tests/` covering wrong-user/tenant isolation, repeat requests, and service-down fallbacks across `FR-01`–`FR-15`.

## Day 4 – Work Done

- Completed Lab 4 by removing `app/capacity.py`, rebuilding `Load`, `estimate()`, and `price_per_user()` from `tests/test_capacity.py` with formula comments and Little's law, and passing `scripts.lab check 4` (`3 passed`).
- Ran `scripts.capacity` across the base case (`10,000` users, `$645/mo`), short context + `30%` cache (`$135.45/mo`), and the `100,000`-user scale/break-it drill (`$6,450/mo`, `41.67` in-flight calls).
- Updated the fixed monthly cost assumption in `scripts/pricing.py` (`$250/month`) and ran `scripts.pricing` for `70%` gross margin unit economics.
- Ran and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 5 – Work Done

- Read `docs/architecture.md` and all seven records in `docs/adr/` (`0001`–`0007`).
- Authored ADR 8 in `docs/adr/0008-shared-db-with-tenant-isolation.md` covering shared database with `tenant_id` isolation vs. database-per-customer.
- Completed the C4 diagram review, the three-architecture proposal for `docs/PRD.md`, the exam results portal drill, and the "Break it on purpose" on-premise data constraint analysis.
- Ran and passed all verification checks (`ruff`, `mypy`, `pytest`, `evaluate`, `trace_matrix`, `secret_scan`).

## Day 6 – Work Done

- Completed Lab 6 by removing `app/config.py` and `app/ports.py`, rebuilding `Settings`/`load_settings()` and the `ChatModel`/`Embedder` `Protocol` interfaces, and passing `scripts.lab check 6` (`4 passed`).
- Compared our rebuilt files against the reference (`scripts.lab compare 6`) and verified production refuses weak/missing `SECRET_KEY` and real providers refuse missing `LLM_API_KEY`.
- Performed the "Break it on purpose" check (`if False:` on the prod secret check -> `1 failed, 3 passed`, failing `test_production_refuses_a_weak_secret`) and restored the check afterward.
- Ran and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 7 – Work Done

- Completed Lab 7 by removing `app/db.py` and `app/repo.py`, rebuilding `Database` (short transactions with `BEGIN IMMEDIATE`, WAL mode, repeatable migrations) and repository queries (`?` bindings, `tenant_id` + department filtering, SHA-256 audit chain), and passing `scripts.lab check 7` (`5 passed`).
- Compared our rebuilt files against the reference (`scripts.lab compare 7`) and audited all `.execute(` SQL queries across `app/` and `app/api/` for `tenant_id` isolation.
- Checked for `psql`/`docker` (not installed on this machine) and reviewed `db/postgres/schema_rls.sql` + `db/postgres/rls_test.sql`.
- Ran and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 8 – Work Done

- Completed Lab 8 by removing `app/security.py`, rebuilding `scrypt` password hashing/verification, account lockout, constant-time dummy-hash login checks, HS256 JWT tokens, DB-backed `user_from_token`, and `require_role`, and passing `scripts.lab check 8` (`5 passed`).
- Compared our rebuilt file against the reference (`scripts.lab compare 8`) and verified production-style sign-in (`200` with `HttpOnly; Max-Age=1800; Path=/; SameSite=strict; Secure` cookie, and `401` on wrong password).
- Executed the "Break it on purpose" check (`if correct:` -> `1 failed, 4 passed`, failing `test_account_locks_after_five_failures_then_opens`) and restored the lockout check afterward.
- Ran and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 9 – Work Done

- Completed Lab 9 by removing `app/chunking.py` and `app/ingest.py`, rebuilding markdown section/overlap chunking (`split_sections`, `split_words`, `chunk_document`) and idempotent ingestion (`parse_front_matter`, `ingest_document` embedding outside the write lock and updating chunks + audit log atomically), and passing `scripts.lab check 9` (`7 passed`).
- Added a custom policy document (`data/docs/acme/training-policy.md`), updated dynamic document count assertions in `tests/test_api.py` and `tests/test_scripts.py`, and ran `scripts.seed` twice (`1` document saved on run 1, `0` on run 2).
- Executed the "Break it on purpose" check (`if False:` on `content_hash` -> `1 failed, 6 passed`, failing `test_saving_twice_changes_nothing`) and restored the hash check afterward.
- Ran and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 10 – Work Done

- Completed Lab 10 by removing `app/retrieval.py` and `app/evaluation.py`, rebuilding BM25, Reciprocal Rank Fusion (`RRF_K = 60`), hybrid `search()` with relevance gate, and evaluation metrics (`recall_at_k`, `mean_reciprocal_rank`, `precision_recall_f1`, `percentile`), and passing `scripts.lab check 10` (`6 passed`).
- Ran `python -m scripts.bench_retrieval` (`100` chunks: `6.2 ms`, `1000` chunks: `75.4 ms`, `10000` chunks: `793.0 ms`) and added 3 custom retrieval test questions to `tests/test_retrieval.py`.
- Executed the "Break it on purpose" check (`needed = 0` -> `1 failed, 5 passed`, failing `test_unrelated_questions_find_nothing`) and restored the gate afterward.
- Ran and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 11 – Work Done

- Completed Lab 11 by removing `app/resilience.py`, rebuilding `retry()` (retryable `ProviderError` only, exponential backoff + random jitter, injectable `sleep`) and thread-safe `CircuitBreaker` (`closed`/`open`/`half-open` with one trial call and injectable `clock`), and passing `scripts.lab check 11` (`12 passed`).
- Compared our rebuilt file against the reference (`scripts.lab compare 11`), reviewed `GeminiModel` thinking-token billing (`total_output_tokens + total_thought_tokens`), and verified degraded fallback against an unreachable endpoint (`status: "degraded"`, `0` tokens, closest passages + citations).
- Completed the Day 11 concurrency/backup-provider drills and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 12 – Work Done

- Completed Lab 12 by removing `app/guardrails.py` and `app/privacy.py`, rebuilding prompt-injection checks, question normalization/length checks, tag escaping, answer citation/canary/link/HTML validation, and structured PII masking (`EMAIL`, `PAN`, `ID_NUMBER`, `PHONE`), and passing `scripts.lab check 12` (`16 passed`).
- Tested 5 new prompt-injection/bypass sentences against `looks_like_injection()` and `RagService.ask()` to verify defense-in-depth when regexes are bypassed.
- Updated `docs/threat-model.md` with design-review risks (unstructured PII / paraphrased leaks and per-process limits at scale) and completed the Day 12 design review drill.
- Executed the "Break it on purpose" check (`if False:` on citation validation -> `2 failed, 14 passed`, failing `test_only_safe_cited_answers_pass`) and restored the check afterward.
- Ran and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 13 – Work Done

- Completed Lab 13 by removing `app/rag.py`, `app/cache.py`, and `app/cost.py`, rebuilding `TTLCache` / `cache_key`, token cost/monthly budget helpers (`cost_usd`, `month_start`, `tokens_this_month`), and `RagService` (check -> permission-filtered search -> `not_found` free exit -> access-scoped cache -> budget -> model -> citation/canary check -> interaction record), and passing `scripts.lab check 13` (`14 passed`).
- Demonstrated repeat-question caching (`first: cached=False, tokens=268/18` -> `second: cached=True, tokens=0/0`).
- Executed the "Break it on purpose" check (removing tenant/admin/departments from `cache_key` -> `1 failed, 13 passed`, failing `test_cache_is_not_shared_across_access_groups`) and restored `cache_key` afterward.
- Completed the Day 13 cache-key drills and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 14 – Work Done

- Completed Lab 14 by removing `app/ratelimit.py` and `app/main.py`, rebuilding thread-safe token-bucket `RateLimiter`, `Gateway` middleware (request IDs, body size limit, CSRF header check, security headers, safe error JSON, metrics, logs), `discover_routes()`, `StaticFiles` mounting, and `create_app()`, and passing `scripts.lab check 14` (`26 passed`).
- Compared our rebuilt files against the reference (`scripts.lab compare 14`) and probed a live `uvicorn` server with bad requests (`401` unauthenticated, `403` missing CSRF header, `403` wrong role, `422` invalid input, `413` body too large).
- Completed the Day 14 status-code and API-versioning drills and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 15 – Work Done

- Completed Lab 15 by removing `app/ml/triage.py`, rebuilding `load_rows()`, `build_pipeline()` (char 3–5 gram TF-IDF + LogisticRegression), gated `train()` (macro F1 >= `0.75` and beating baseline), SHA-256-verified `Triage` loader, `REVIEW_BELOW = 0.40` human-review fallback, and `load_triage()`, and passing `scripts.lab check 15` (`7 passed`).
- Compared our rebuilt file against the reference (`scripts.lab compare 15`), re-trained `var/model` (`macro F1: 0.771` on 40 holdout rows), and evaluated on 20 newly written test tickets in `data/tickets_fresh.csv` (`0.75` raw accuracy / `0.744` macro F1; `0.778` accuracy on the 18 routed tickets with 2 sent to `needs_review`).
- Executed the "Break it on purpose" check (`REVIEW_BELOW = 0.0` -> `1 failed, 6 passed`, failing `test_unclear_text_goes_to_a_person`) and restored `REVIEW_BELOW = 0.40` afterward.
- Completed the Day 15 ML evaluation/drift drills and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 16 – Work Done

- Completed Lab 16 by removing `app/agent.py` and `app/tickets.py`, rebuilding idempotent `TicketService` (`create`, `create_in`, `list_for`, PII masking, ML triage, audit log) and bounded `AgentService` (3-tool allowlist, strict Pydantic `extra="forbid"` schemas, 4-step / 6,000-token / repeat-call limits, 5-minute single-use `pending_actions` confirmation claimed in the same transaction as ticket creation), and passing `scripts.lab check 16` (`18 passed`).
- Compared our rebuilt files against the reference (`scripts.lab compare 16`) and verified the live Helpdesk 3-step approval flow (`POST /api/agent` -> `needs_approval`, `POST /api/agent/confirm` -> `201`, token replay -> `404`).
- Completed the Day 16 agent security drills and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 17 – Work Done
- Completed Lab 17 by removing `app/mcp_server.py`, inspecting the installed `mcp` `2.3.0` `MCPServer` API, rebuilding `build_server()` (read-only `search_documents` and `list_my_tickets` keeping user access rights) and `main()` (`MCP_USER_EMAIL` over `stdio`), and passing `scripts.lab check 17` (`3 passed`).
- Ran `python -m scripts.mcp_check` over `stdio`, confirming both read-only tools and the annual leave policy response for `asha@acme.example`, and compared our file against the reference (`scripts.lab compare 17`).
- Executed the "Break it on purpose" check (renaming `list_my_tickets` to `delete_all_tickets` -> `1 failed, 2 passed`, failing `test_only_read_tools_are_offered`) and restored `list_my_tickets` afterward.
- Completed the Day 17 MCP scaling/safety drills and passed all lint, type, evaluation, traceability, secret-scan, and `pytest` checks (`150 passed`).

## Day 18 – Work Done
- Ran `python -m scripts.lab start 18` to remove `web/src/styles.css` and rebuilt an accessible stylesheet from scratch with all 9 color variables (`--ink`, `--muted`, `--paper`, `--page`, `--brand`, `--on-brand`, `--good`, `--bad`, `--line`) meeting >= 4.5 contrast across all UI pairs, `:focus-visible` keyboard outlines, system fonts, and a responsive layout down to `360px` width.
- Executed `npm run typecheck`, `npm run build`, `python -m scripts.ui_check`, `python -m scripts.lab check 18` (`3 passed`), and `python -m scripts.lab compare 18` (and verified `playwright` is not installed for optional `scripts.browser_check`).
- Performed the "Break it on purpose" check by temporarily lowering `--muted` to `#a8b3bd` (`1 failed, 2 passed` on `tests/test_web.py`, flagging `low contrast muted on paper: 2.1` and `low contrast muted on page: 2.0`), then restored `--muted` to `#4b5563`.
- Answered the Day 18 UI/UX drills (first-time Ask page trust cues and `"the AI is unavailable"` fallback screen design) and verified all lint, type, evaluation, traceability, secret-scan, UI, and `pytest` checks pass.
