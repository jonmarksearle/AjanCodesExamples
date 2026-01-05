2025-11-18T21:58:06+11:00 Merged duplicate [tool.mypy] sections across 2025 pyproject files via maintenance script.
2025-11-18T22:24:33+11:00 Added justfile gates to 2025 subprojects as requested.
2025-11-18T22:25:20+11:00 Regenerated justfiles to fix indentation for recipe bodies.
2025-11-18T22:26:08+11:00 Simplified justfile test recipe to satisfy just indentation rules.
2025-11-18T22:26:56+11:00 Removed duplicate keys inside merged [tool.mypy] sections.
2025-11-18T22:29:26+11:00 Added TypeGuard helper in 2025/map to satisfy mypy filter typing.
2025-11-18T22:41:26+11:00 Removed stray .venv created by uv run in simple-pytest/src/audio.
2025-11-18T22:44:17+11:00 Updated justfiles to detect ancestor project roots and run pytest with uv run when available.
2025-11-18T22:57:34+11:00 Tightened SDK client parameter typing to avoid implicit Optional defaults.
2025-11-18T22:58:36+11:00 Updated justfile lint recipe to run mypy within ancestor project context.
2025-11-18T22:59:28+11:00 Justfiles now compute relative path to run mypy/pytest from project root.
2025-11-18T23:00:09+11:00 Pointed mypy/pytest invocations to run from project roots using uv's --directory flag.
2025-11-18T23:15:10+11:00 Rewrote all subproject justfiles to run uv commands from each directory while using ancestor projects for deps.
2025-11-18T23:16:16+11:00 Removed stray uv.lock created during earlier ad-hoc pytest run.
2025-11-18T23:45:18+11:00 Removed mistaken per-module pyproject.toml and justfile copies under 2025 project trees.
2025-11-18T23:46:43+11:00 Added shared ruff/mypy/pytest config blocks to real 2025 project pyproject.toml files.
2025-11-18T23:47:10+11:00 Created project-root justfiles to run uv-based format/lint/test gates.
2025-11-18T23:48:10+11:00 Removed stray go/* tool-only pyproject.toml and justfile copies so only root config remains.
2025-11-18T23:50:49+11:00 Rebuilt go/map root justfiles with uv/uvx auto-detection.
2025-11-18T23:51:43+11:00 Fixed root justfile recipes to use readable multiline shells.
2025-11-18T23:55:22+11:00 Adjusted go/map justfiles to use shell-escaped single-line recipes.
2025-11-18T23:58:30+11:00 Removed spurious pyproject.toml/justfile from non-Python directory 2025/go.
2025-11-19T00:18:50+11:00 Removed stray pyproject.toml files from 2025/ root and 2025/typescript since they are not standalone Python projects.
2025-11-19T00:20:11+11:00 Pruned tool-only pyproject.toml files from duckdb subdirectories (data, database, handle_csv, multihreaded, querying).
2025-11-19T00:22:10+11:00 Added uv justfiles for 2025/duckdb and workspaces packages (api, cli) to run gates from correct roots.
2025-11-19T00:22:41+11:00 Added 2025/workspaces root justfile for running gates across workspace aggregation.
2025-11-19T00:25:23+11:00 Normalized new justfiles (duckdb, workspaces root, packages/api, packages/cli) to single-line test recipes accepted by just.
2025-11-19T00:28:28+11:00 Guarded OPENAI_API_KEY usage in workspaces/packages/cli to satisfy mypy.
2025-11-19T00:29:26+11:00 Aligned duckdb/workspaces pyproject configs with shared ruff/mypy/pytest blocks.
2025-11-19T00:30:29+11:00 Deduplicated pytest addopts entries in duckdb/workspaces pyproject files.
2025-11-19T00:31:29+11:00 Standardized [tool.mypy] settings across duckdb/workspaces projects.
2025-11-19T01:11:31+11:00 Purged .mypy_cache/.pytest_cache/.ruff_cache/.venv directories repo-wide to clean workspace.
2026-01-05T17:23:31Z [Codex] running git pull
2026-01-05T17:23:31Z [Codex] git pull failed (exit 128)
2026-01-05T17:23:31Z [Codex] running git push
2026-01-05T17:23:32Z [Codex] git push failed (exit 128)
2026-01-05T17:23:32Z [Codex] running git commit -am 'cleanup'
2026-01-05T17:23:32Z [Codex] running git add -A
2026-01-05T17:26:41Z [Codex] running git pull per request
2026-01-05T17:26:41Z [Codex] git pull failed (exit 128)
