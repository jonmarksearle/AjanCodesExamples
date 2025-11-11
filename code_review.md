# Code Review Report (standards violations only)

Standards source: /home/jon/Work/CODE_STANDARDS.md
Generated: 2025-11-12T02:17:44+11:00

## Project: (root)

Standards consulted: /home/jon/Work/CODE_STANDARDS.md

### 2022/ab_testing/from_config/gui.py
- Violation: Missing one-line docstring for '__init__' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (24 > 10) (lines 18-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'on_open' too long (11 > 10) (lines 43-53)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'on_open' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/ab_testing/from_config/main.py
- Violation: Missing type hints on return type in 'main' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/ab_testing/simple_feature_flag.py
- Violation: Missing one-line docstring for '__init__' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (24 > 10) (lines 18-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'on_open' too long (11 > 10) (lines 43-53)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'on_open' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 62)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/ab_testing/with_tracking/feature.py
- Violation: Missing one-line docstring for 'read_config' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/ab_testing/with_tracking/gui.py
- Violation: Missing one-line docstring for '__init__' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (32 > 10) (lines 20-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'on_open' too long (11 > 10) (lines 53-63)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'on_open' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/ab_testing/with_tracking/main.py
- Violation: Missing type hints on return type in 'main' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/adapter/adapter/main.py
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/adapter/adapter_partial/main.py
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/async/after-1/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/async/after-1/main.py
- Violation: Function 'main' too long (29 > 10) (lines 9-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/async/after-2/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/async/after-2/main.py
- Violation: Function 'main' too long (32 > 10) (lines 19-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/async/before/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/async/before/main.py
- Violation: Function 'main' too long (29 > 10) (lines 7-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/asyncio_gather.py
- Violation: Function 'main' too long (11 > 10) (lines 26-36)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/asyncio_iter.py
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/sync_to_async_before.py
- Violation: Missing one-line docstring for 'counter' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/sync_to_async_correct.py
- Violation: Missing one-line docstring for 'counter' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/sync_to_async_wrong.py
- Violation: Missing one-line docstring for 'counter' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/bridge_pattern/with_abc/main.py
- Violation: Function 'main' too long (22 > 10) (lines 10-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/bridge_pattern/with_function/main.py
- Violation: Function 'main' too long (19 > 10) (lines 10-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/bridge_pattern/with_protocol/main.py
- Violation: Function 'main' too long (21 > 10) (lines 10-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/cicd/create_db.py
- Violation: Function 'main' too long (22 > 10) (lines 26-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/cicd/functions/main.py
- Violation: Function 'channel_api' too long (11 > 10) (lines 6-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'channel_api' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/cicd/functions/operations.py
- Violation: Function 'get_channel' too long (19 > 10) (lines 11-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_channel' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/cicd/functions/routes.py
- Violation: Missing type hints on return type in 'channel' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'index' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast/after/main.py
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/after/scrape/dir.py
- Violation: Function 'change_dir' too long (11 > 10) (lines 7-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'change_dir' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast/after/scrape/export.py
- Violation: Missing type hints on return type in 'export_data' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'export_data' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/after/scrape/fetch.py
- Violation: Missing one-line docstring for 'fetch_terms_from_doi' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'fetch_terms_from_pubid' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'fetch_terms_from_pdf_files' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/after/scrape/json.py
- Violation: Function 'download' too long (61 > 10) (lines 22-82)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'download' (line 22)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on params: item in 'get_data_entry' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'get_data_entry' (line 92)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/code_roast/after/scrape/pdf.py
- Violation: Multi-line docstring in 'compute_filtered_tokens' (line 24)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in '__init__' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'scrape' too long (35 > 10) (lines 46-80)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'scrape' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/after/scrape/scihub.py
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'download' too long (24 > 10) (lines 27-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'download' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'download' (line 27)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'enrich_scrape' too long (19 > 10) (lines 52-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'enrich_scrape' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'enrich_scrape' (line 52)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/code_roast/after/test_pdf.py
- Violation: Missing type hints on return type in 'test_filtered_tokens_empty' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_filtered_tokens_stop' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_filtered_tokens_stop' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/before/main.py
- Violation: Import not at top of file (line 47)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 48)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 49)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 50)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 51)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 52)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 53)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 54)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 55)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 56)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 57)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 58)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 59)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 61)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 64)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 67)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 68)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 69)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 70)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 71)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 72)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 73)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Missing type hints on params: cls, slookup_code, return type in '__init_subclass__' (line 106)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__new__' too long (16 > 10) (lines 110-125)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: cls, return type in '__new__' (line 110)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in '__new__' (line 110)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'download' too long (25 > 10) (lines 137-161)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'download' (line 137)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'download' (line 137)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'enrich_scrape' too long (17 > 10) (lines 163-179)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'enrich_scrape' (line 163)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'enrich_scrape' (line 163)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'download' too long (62 > 10) (lines 187-248)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'download' (line 187)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on params: item in 'get_data_entry' (line 258)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'get_data_entry' (line 258)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'download' too long (21 > 10) (lines 271-291)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'download' (line 271)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'get_tokens' too long (11 > 10) (lines 293-303)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_tokens' (line 293)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on params: li in '_overlap' (line 305)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'get_target_words' too long (25 > 10) (lines 309-333)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'get_target_words' (line 309)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'get_bycatch_words' too long (22 > 10) (lines 335-356)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'get_bycatch_words' (line 335)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'get_bycatch_words' (line 335)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'get_research_words' too long (27 > 10) (lines 358-384)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'get_research_words' (line 358)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'get_wordscore' (line 386)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'change_dir' too long (11 > 10) (lines 417-427)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'change_dir' (line 417)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cls, dlookup_code, return type in '__init_subclass__' (line 442)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__new__' too long (17 > 10) (lines 446-462)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: cls, target, return type in '__new__' (line 446)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__new__' (line 446)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 473)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'fetch_terms' (line 478)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'fetch_terms' (line 478)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 493)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 493)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'fetch_terms' too long (12 > 10) (lines 502-513)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'fetch_terms' (line 502)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'fetch_terms' (line 502)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 523)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 523)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'fetch_terms' (line 534)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'fetch_terms' (line 534)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'export' too long (11 > 10) (lines 548-558)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'export' (line 548)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'export' (line 548)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 561-571)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 561)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 561)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_battleship/after.py
- Violation: Function 'read_int' too long (15 > 10) (lines 16-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'to_string' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'read_guess' too long (13 > 10) (lines 61-73)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'turn' too long (11 > 10) (lines 76-86)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'play_game' too long (28 > 10) (lines 89-116)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 119)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_battleship/before.py
- Violation: Function '__init__' too long (12 > 10) (lines 16-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: players, return type in '__init__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: max_x, max_y, return type in 'create_matrix' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_matrix' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'print_board' too long (16 > 10) (lines 49-64)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: board_in, return type in 'print_board' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'print_board' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'user_input' too long (11 > 10) (lines 73-83)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'user_input' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'user_input' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'player_guesses' too long (21 > 10) (lines 92-112)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'player_guesses' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'player_guesses' (line 92)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'game_logic' too long (23 > 10) (lines 119-141)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'game_logic' (line 119)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'game_logic' (line 119)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 148-158)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 148)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 148)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'battleship_run' too long (13 > 10) (lines 167-179)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'battleship_run' (line 167)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'battleship_run' (line 167)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_rpsls/after/cli.py
- Violation: Function 'pick_player_entity' too long (11 > 10) (lines 12-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'pick_player_entity' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'display_rules' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'display_scores' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_rpsls/after/game.py
- Violation: Function 'turn' too long (17 > 10) (lines 16-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'turn' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'play' too long (12 > 10) (lines 34-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'play' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'play' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_rpsls/after/rules.py
- Violation: Function 'get_winner' too long (15 > 10) (lines 20-34)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/code_roast_rpsls/after/ui.py
- Violation: Multi-line docstring in 'pick_player_entity' (line 8)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'pick_cpu_entity' (line 16)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'display_current_round' (line 30)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/code_roast_rpsls/before/game.py
- Violation: Function '__init__' too long (19 > 10) (lines 11-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'get_user_input' too long (18 > 10) (lines 36-53)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_user_input' (line 36)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'get_cpu_input' (line 55)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'display_current_round' (line 64)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'display_round_winner' (line 78)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'do_turn' too long (17 > 10) (lines 88-104)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_user_name' (line 107)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in 'play' (line 116)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast_rpsls/before/rules.py
- Violation: Function 'get_winner' too long (23 > 10) (lines 52-74)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_winner' (line 52)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/code_roast_rpsls/before/scoreboard.py
- Violation: Missing type hints on return type in 'register_player' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'display_scores' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'display_scores' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_tower_defense/after/TowerDefense.py
- Violation: Missing type hints on return type in '__init__' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'initialize' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'initialize' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (36 > 10) (lines 83-118)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 83)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 83)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'paint' too long (13 > 10) (lines 120-132)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'paint' (line 120)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 120)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'set_state' (line 134)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 139)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'loadMap' too long (20 > 10) (lines 143-162)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: mapName, return type in 'loadMap' (line 143)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'loadMap' (line 143)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'saveMap' (line 164)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'saveMap' (line 164)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 171)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 174)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (12 > 10) (lines 179-190)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 179)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 179)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'getWave' (line 192)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'getWave' (line 192)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'findSpawn' too long (15 > 10) (lines 202-216)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'findSpawn' (line 202)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'findSpawn' (line 202)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'move' too long (12 > 10) (lines 218-229)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'move' (line 218)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 218)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'decideMove' too long (47 > 10) (lines 231-277)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'decideMove' (line 231)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'decideMove' (line 231)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'spawnMonster' (line 279)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update' too long (11 > 10) (lines 284-294)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 284)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 284)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 296)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 301)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 301)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'checkPress' (line 319)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'checkPress' (line 319)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'paint' (line 326)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 326)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 338)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: click, x, y, return type in 'checkPress' (line 344)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 350)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 353)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, myType, return type in '__init__' (line 358)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 362)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 368)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 371)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pressed' (line 371)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 380)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 383)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 390)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 393)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pressed' (line 393)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 402)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 402)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: click, x, y, return type in 'buttonsCheck' (line 411)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'buttonsCheck' (line 411)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'displaySpecific' too long (60 > 10) (lines 418-477)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'displaySpecific' (line 418)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'displaySpecific' (line 418)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'displayGeneric' too long (14 > 10) (lines 479-492)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'displayGeneric' (line 479)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'displayGeneric' (line 479)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 496)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 496)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 506)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'paint' (line 510)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (20 > 10) (lines 518-537)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: game, return type in '__init__' (line 518)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 518)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'onselect' (line 539)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'onselect' (line 539)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (22 > 10) (lines 548-569)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 548)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 548)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'clicked' (line 571)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event, return type in 'released' (line 576)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'motion' too long (21 > 10) (lines 581-601)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: event, return type in 'motion' (line 581)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'motion' (line 581)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (15 > 10) (lines 603-617)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 603)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 603)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'paint' too long (21 > 10) (lines 619-639)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 619)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 619)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 643)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 646)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 649)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 654)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 657)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 660)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, return type in '__init__' (line 665)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 665)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 675)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 675)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'gotMonster' (line 684)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 688)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, target, return type in '__init__' (line 693)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 699)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 699)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'checkHit' (line 706)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, target, slow, return type in '__init__' (line 712)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'gotMonster' (line 718)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, angle, givenRange, return type in '__init__' (line 726)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 726)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'checkHit' (line 737)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'checkHit' (line 737)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'gotMonster' (line 744)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 750)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 750)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (11 > 10) (lines 762-772)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 762)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 762)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 774)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'upgrade' (line 777)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'upgrade' (line 777)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'sold' (line 785)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paintSelect' (line 788)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paintSelect' (line 788)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 798)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 803)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 803)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 810)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 815)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'prepareShot' too long (27 > 10) (lines 821-847)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'prepareShot' (line 821)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'prepareShot' (line 821)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 851)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 851)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'nextLevel' (line 861)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'nextLevel' (line 861)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'shoot' too long (12 > 10) (lines 870-881)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'shoot' (line 870)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'shoot' (line 870)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 885)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 885)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 894)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 899)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 899)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 909)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 916)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 916)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 925)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'shoot' (line 925)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (18 > 10) (lines 934-951)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 934)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 934)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 953)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 958)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 958)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'positionFormula' too long (26 > 10) (lines 968-993)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: distance, return type in 'positionFormula' (line 968)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'positionFormula' (line 968)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 995)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'gotThrough' (line 1000)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'die' (line 1005)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'paint' too long (18 > 10) (lines 1009-1026)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 1009)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 1009)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1030)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1030)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1041)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1041)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1050)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1058)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1058)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1067)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'killed' (line 1067)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1076)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1076)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1085)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'killed' (line 1085)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1096)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1096)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1107)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1107)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (11 > 10) (lines 1118-1128)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1118)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1118)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'hoveredOver' too long (20 > 10) (lines 1130-1149)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: click, game, return type in 'hoveredOver' (line 1130)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'hoveredOver' (line 1130)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 1151)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: draw, return type in 'paint' (line 1154)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1162)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1167)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1173)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 1178)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast_tower_defense/after/game.py
- Violation: Missing type hints on return type in 'update' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'paint' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (24 > 10) (lines 15-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_object' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'remove_object' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'run' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_run' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_run' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'end' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'paint' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast_tower_defense/before/TowerDefense.py
- Violation: Function '__init__' too long (35 > 10) (lines 60-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'run' (line 96)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 96)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'end' (line 105)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update' too long (43 > 10) (lines 108-150)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 108)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 108)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'paint' too long (17 > 10) (lines 152-168)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'paint' (line 152)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 152)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 172)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'loadMap' too long (20 > 10) (lines 176-195)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: mapName, return type in 'loadMap' (line 176)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'loadMap' (line 176)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'saveMap' (line 197)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'saveMap' (line 197)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 204)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (13 > 10) (lines 209-221)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: game, return type in '__init__' (line 209)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 209)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'getWave' (line 223)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'getWave' (line 223)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'findSpawn' too long (15 > 10) (lines 234-248)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'findSpawn' (line 234)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'findSpawn' (line 234)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'move' too long (12 > 10) (lines 250-261)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'move' (line 250)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 250)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'decideMove' too long (47 > 10) (lines 263-309)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'decideMove' (line 263)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'decideMove' (line 263)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'spawnMonster' (line 311)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 316)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 316)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 328)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 328)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: click, x, y, return type in 'checkPress' (line 336)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 341)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 341)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 353)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: click, x, y, return type in 'checkPress' (line 359)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 365)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 368)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, myType, return type in '__init__' (line 373)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 377)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 383)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 386)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pressed' (line 386)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 395)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 398)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 405)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 408)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pressed' (line 408)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 417)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 417)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: click, x, y, return type in 'buttonsCheck' (line 426)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'buttonsCheck' (line 426)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'displaySpecific' too long (60 > 10) (lines 433-492)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'displaySpecific' (line 433)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'displaySpecific' (line 433)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'displayGeneric' too long (14 > 10) (lines 494-507)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'displayGeneric' (line 494)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'displayGeneric' (line 494)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 511)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 511)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 521)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'paint' (line 525)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (20 > 10) (lines 533-552)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: game, return type in '__init__' (line 533)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 533)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'onselect' (line 554)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'onselect' (line 554)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (22 > 10) (lines 563-584)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: game, return type in '__init__' (line 563)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 563)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'clicked' (line 586)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event, return type in 'released' (line 591)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'motion' too long (21 > 10) (lines 596-616)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: event, return type in 'motion' (line 596)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'motion' (line 596)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (15 > 10) (lines 618-632)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 618)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 618)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'paint' too long (21 > 10) (lines 634-654)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 634)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 634)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 658)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 661)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 664)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 669)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 672)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 675)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, return type in '__init__' (line 680)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 680)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 690)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 690)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'gotMonster' (line 701)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 705)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, target, return type in '__init__' (line 710)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 716)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'checkHit' (line 721)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, target, slow, return type in '__init__' (line 727)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'gotMonster' (line 733)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, angle, givenRange, return type in '__init__' (line 741)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 741)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'checkHit' (line 752)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'checkHit' (line 752)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'gotMonster' (line 759)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 765)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 765)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (11 > 10) (lines 774-784)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 774)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 774)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 786)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'upgrade' (line 789)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'upgrade' (line 789)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'sold' (line 797)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paintSelect' (line 800)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paintSelect' (line 800)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 810)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 815)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 815)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 822)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 827)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'prepareShot' too long (27 > 10) (lines 833-859)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'prepareShot' (line 833)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'prepareShot' (line 833)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 863)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 863)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'nextLevel' (line 873)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'nextLevel' (line 873)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'shoot' too long (12 > 10) (lines 882-893)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'shoot' (line 882)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'shoot' (line 882)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 897)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 897)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 906)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 911)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 911)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 921)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 928)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 928)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 937)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'shoot' (line 937)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (18 > 10) (lines 946-963)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 946)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 946)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 965)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 970)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 970)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'positionFormula' too long (26 > 10) (lines 980-1005)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: distance, return type in 'positionFormula' (line 980)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'positionFormula' (line 980)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1007)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'gotThrough' (line 1012)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'die' (line 1017)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'paint' too long (18 > 10) (lines 1021-1038)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 1021)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 1021)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1042)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1042)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1053)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1053)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1062)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1070)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1070)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1079)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'killed' (line 1079)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1088)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1088)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1097)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'killed' (line 1097)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1108)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1108)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1119)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1119)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (11 > 10) (lines 1130-1140)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1130)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1130)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'hoveredOver' too long (20 > 10) (lines 1142-1161)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: click, game, return type in 'hoveredOver' (line 1142)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'hoveredOver' (line 1142)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 1163)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: draw, return type in 'paint' (line 1166)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1174)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1179)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1185)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_smells/after.py
- Violation: Function 'payout_a_holiday' too long (11 > 10) (lines 59-69)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (14 > 10) (lines 111-124)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/code_smells/before.py
- Violation: Function 'take_a_holiday' too long (20 > 10) (lines 21-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'pay_employee' too long (11 > 10) (lines 92-102)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (14 > 10) (lines 105-118)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/command_transaction_vs_state/with_state/banking/commands.py
- Violation: Missing one-line docstring for 'execute' (line 85)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_transaction_vs_state/with_state/banking/controller.py
- Violation: Missing one-line docstring for 'undo' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'redo' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_transaction_vs_state/with_state/main.py
- Violation: Function 'main' too long (39 > 10) (lines 7-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_transaction_vs_state/with_transaction/banking/bank.py
- Violation: Missing type hints on return type in 'clear_cache' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/command_transaction_vs_state/with_transaction/main.py
- Violation: Function 'main' too long (43 > 10) (lines 7-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_with_undo/after/banking/commands.py
- Violation: Missing one-line docstring for 'execute' (line 85)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_with_undo/after/banking/controller.py
- Violation: Missing one-line docstring for 'undo' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'redo' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_with_undo/after/main.py
- Violation: Function 'main' too long (39 > 10) (lines 7-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_with_undo/before/main.py
- Violation: Function 'main' too long (20 > 10) (lines 5-24)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/dataset.py
- Violation: Missing type hints on return type in '__init__' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__len__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_x' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_x' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'preprocess_x' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_y' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_y' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'create_dataloader' too long (17 > 10) (lines 62-78)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_dataloader' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/load_data.py
- Violation: Function 'load_image_data' too long (20 > 10) (lines 18-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_image_data' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_label_data' too long (17 > 10) (lines 40-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_label_data' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/metrics.py
- Violation: Missing type hints on return type in 'update' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/configs/after/ds/models.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/runner.py
- Violation: Function '__init__' too long (17 > 10) (lines 15-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'avg_accuracy' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run' too long (13 > 10) (lines 37-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '_run_single' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '_run_single' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_run_single' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'reset' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run_epoch' too long (22 > 10) (lines 73-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run_epoch' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run_epoch' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/tensorboard.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/tracking.py
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_stage' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/utils.py
- Violation: Missing one-line docstring for 'create_experiment_log_dir' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_from_existing' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/main.py
- Violation: Function 'main' too long (49 > 10) (lines 18-66)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/parse_raw_data.py
- Violation: Function 'main' too long (12 > 10) (lines 24-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'make_tree' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/dataset.py
- Violation: Missing type hints on return type in '__init__' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__len__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_x' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_x' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'preprocess_x' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_y' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_y' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'create_dataloader' too long (11 > 10) (lines 62-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_dataloader' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/load_data.py
- Violation: Function 'load_image_data' too long (20 > 10) (lines 18-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_image_data' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_label_data' too long (17 > 10) (lines 40-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_label_data' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/metrics.py
- Violation: Missing type hints on return type in 'update' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/configs/before/ds/models.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/runner.py
- Violation: Function '__init__' too long (17 > 10) (lines 15-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'avg_accuracy' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run' too long (13 > 10) (lines 37-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '_run_single' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '_run_single' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_run_single' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'reset' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run_epoch' too long (22 > 10) (lines 73-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run_epoch' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run_epoch' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/tensorboard.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/tracking.py
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_stage' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/utils.py
- Violation: Missing one-line docstring for 'create_experiment_log_dir' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_from_existing' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/main.py
- Violation: Function 'main' too long (36 > 10) (lines 25-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/parse_raw_data.py
- Violation: Function 'main' too long (12 > 10) (lines 24-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'make_tree' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/plot.py
- Violation: Function 'load' too long (14 > 10) (lines 26-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'sample' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'plot' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'plot' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/context_manager/sqlite.py
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/context_manager/sqlite_context.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__enter__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__exit__' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/context_manager/sqlite_context_async.py
- Violation: Missing type hints on return type in 'main' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/context_manager/sqlite_context_decorator.py
- Violation: Missing type hints on return type in 'open_db' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'open_db' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/coupling/Introduce_abstraction.py
- Violation: Function '__init__' too long (18 > 10) (lines 27-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'send_message' too long (22 > 10) (lines 54-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_message' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/inheritance.py
- Violation: Missing one-line docstring for '__init__' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'find_hits' too long (14 > 10) (lines 20-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'find_hits' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/inheritance_after.py
- Violation: Missing one-line docstring for 'create_elastic_client' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'find_hits' too long (14 > 10) (lines 21-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'find_hits' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/intimacy_after.py
- Violation: Function 'generate_breadcrumbs' too long (11 > 10) (lines 27-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_breadcrumbs' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/intimacy_before.py
- Violation: Function 'generate_breadcrumbs' too long (16 > 10) (lines 27-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_breadcrumbs' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/separate_creation.py
- Violation: Function '__init__' too long (14 > 10) (lines 12-25)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'send_message' too long (20 > 10) (lines 35-54)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_message' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/separate_creation_after.py
- Violation: Function 'create_mime_multipart' too long (16 > 10) (lines 12-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_mime_multipart' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (14 > 10) (lines 31-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'send_message' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part1/src/components/bar_chart.py
- Violation: Function 'render' too long (18 > 10) (lines 11-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_bar_chart' detected (line 18)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'update_bar_chart' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part1/src/components/layout.py
- Violation: Function 'create_layout' too long (15 > 10) (lines 7-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_layout' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part1/src/components/nation_dropdown.py
- Violation: Function 'render' too long (27 > 10) (lines 8-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_nations' detected (line 15)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part2/main.py
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part2/src/components/bar_chart.py
- Violation: Function 'render' too long (37 > 10) (lines 11-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_bar_chart' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'update_bar_chart' too long (26 > 10) (lines 20-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_bar_chart' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'create_pivot_table' detected (line 28)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'create_pivot_table' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part2/src/components/category_dropdown.py
- Violation: Function 'render' too long (34 > 10) (lines 10-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_categories' detected (line 22)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part2/src/components/layout.py
- Violation: Function 'create_layout' too long (18 > 10) (lines 13-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_layout' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part2/src/components/month_dropdown.py
- Violation: Function 'render' too long (32 > 10) (lines 10-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_months' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part2/src/components/pie_chart.py
- Violation: Function 'render' too long (30 > 10) (lines 11-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_pie_chart' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'update_pie_chart' too long (19 > 10) (lines 20-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_pie_chart' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part2/src/components/year_dropdown.py
- Violation: Function 'render' too long (28 > 10) (lines 10-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_years' detected (line 18)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part2/src/data/loader.py
- Violation: Function 'load_transaction_data' too long (14 > 10) (lines 13-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_transaction_data' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/main.py
- Violation: Function 'main' too long (13 > 10) (lines 14-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/components/bar_chart.py
- Violation: Function 'render' too long (28 > 10) (lines 12-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_bar_chart' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'update_bar_chart' too long (17 > 10) (lines 21-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_bar_chart' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/components/category_dropdown.py
- Violation: Function 'render' too long (30 > 10) (lines 11-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_categories' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part3/src/components/layout.py
- Violation: Function 'create_layout' too long (18 > 10) (lines 14-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_layout' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/components/month_dropdown.py
- Violation: Function 'render' too long (28 > 10) (lines 11-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_months' detected (line 19)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part3/src/components/pie_chart.py
- Violation: Function 'render' too long (27 > 10) (lines 11-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_pie_chart' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'update_pie_chart' too long (16 > 10) (lines 20-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_pie_chart' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/components/year_dropdown.py
- Violation: Function 'render' too long (25 > 10) (lines 11-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_years' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part3/src/data/loader.py
- Violation: Missing one-line docstring for 'convert_date_locale' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'date_repr' detected (line 32)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'translate_category_language' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'translate' detected (line 40)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'load_transaction_data' too long (18 > 10) (lines 51-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_transaction_data' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/data/source.py
- Violation: Function 'filter' too long (16 > 10) (lines 16-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'filter' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_pivot_table' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dataclasses_revisited/dataclasses_example.py
- Violation: Missing type hints on return type in '__init__' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/dataclasses_revisited/kw_only.py
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/dataclasses_revisited/slots.py
- Violation: Missing type hints on return type in 'get_set_delete' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/dataset.py
- Violation: Missing type hints on return type in '__init__' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__len__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_x' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_x' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'preprocess_x' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_y' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_y' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'create_dataloader' too long (11 > 10) (lines 62-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_dataloader' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/load_data.py
- Violation: Function 'load_image_data' too long (20 > 10) (lines 18-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_image_data' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_label_data' too long (17 > 10) (lines 40-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_label_data' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/metrics.py
- Violation: Missing type hints on return type in 'update' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/datascience_tips/after/ds/models.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/runner.py
- Violation: Function '__init__' too long (17 > 10) (lines 15-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'avg_accuracy' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run' too long (13 > 10) (lines 37-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '_run_single' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '_run_single' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_run_single' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'reset' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run_epoch' too long (22 > 10) (lines 73-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run_epoch' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run_epoch' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/tensorboard.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/tracking.py
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_stage' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/utils.py
- Violation: Missing one-line docstring for 'create_experiment_log_dir' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_from_existing' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/main.py
- Violation: Function 'main' too long (36 > 10) (lines 25-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/parse_raw_data.py
- Violation: Function 'main' too long (12 > 10) (lines 24-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'make_tree' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/plot.py
- Violation: Function 'load' too long (14 > 10) (lines 26-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'sample' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'plot' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'plot' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/dataset.py
- Violation: Missing type hints on return type in '__init__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__len__' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: idx in '__getitem__' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_x' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_x' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'preprocess_x' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_y' (line 54)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_y' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_train_dataloader' (line 64)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_test_dataloader' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/load_data.py
- Violation: Function 'load_test_data' too long (23 > 10) (lines 20-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'load_test_data' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_test_data' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_train_data' too long (24 > 10) (lines 45-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'load_train_data' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_train_data' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_test_labels' too long (18 > 10) (lines 71-88)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'load_test_labels' (line 71)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_test_labels' (line 71)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_train_labels' too long (18 > 10) (lines 91-108)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'load_train_labels' (line 91)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_train_labels' (line 91)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/metrics.py
- Violation: Missing type hints on return type in '__init__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__str__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'reset' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/datascience_tips/before/src/models.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'forward' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'forward' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/tracking.py
- Violation: Missing type hints on return type in 'add_batch_metric' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_hparams' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_batch_metrics' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metrics' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: create, return type in '__init__' (line 50)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_stage' (line 55)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: log_dir, create, return type in '_validate_log_dir' (line 63)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 72)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 76)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 80)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 92)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_hparams' (line 99)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: metrics, return type in '_validate_hparam_metric_keys' (line 104)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_hparam_metric_keys' (line 104)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/utils.py
- Violation: Missing type hints on params: parents in 'generate_tensorboard_experiment_directory' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: root, return type in 'create_from_missing' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: root, return type in 'create_from_existing' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_from_existing' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/compose_example.py
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datetime/datetime_basic.py
- Violation: Function 'main' too long (16 > 10) (lines 6-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datetime/datetime_tz.py
- Violation: Function 'main' too long (15 > 10) (lines 7-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datetime/pendulum_example.py
- Violation: Function 'main' too long (57 > 10) (lines 5-61)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/encapsulation/customer.py
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_send_welcome_email' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_send_welcome_email' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/encapsulation/order.py
- Violation: Missing type hints on return type in 'add_item' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/after/main.py
- Violation: Function 'main' too long (26 > 10) (lines 9-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/even_more_code_smells/after/pos/order.py
- Violation: Missing type hints on return type in 'set_status' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/after/pos/payment.py
- Violation: Missing type hints on return type in '__init__' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/after/pos/system.py
- Violation: Missing type hints on return type in '__init__' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/before/main.py
- Violation: Function 'main' too long (14 > 10) (lines 6-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/even_more_code_smells/before/pos/order.py
- Violation: Missing type hints on return type in 'set_status' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/before/pos/payment.py
- Violation: Missing type hints on return type in '__init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_payment' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/even_more_code_smells/before/pos/system.py
- Violation: Missing type hints on return type in '__init__' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'register_order' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/f_strings/main.py
- Violation: Missing type hints on return type in '__str__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (112 > 10) (lines 15-126)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/f_strings/speed.py
- Violation: Missing type hints on return type in 'perc_format' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'str_format' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'f_string' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'template' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (30 > 10) (lines 33-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/before/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/before/main.py
- Violation: Function '__init__' too long (14 > 10) (lines 16-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_ui' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'toggle' too long (19 > 10) (lines 41-59)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'toggle' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'display_status' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 70)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/before/network/connection.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'connect' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'send' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/with_controller/gui.py
- Violation: Function '__init__' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_ui' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_controller/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/with_controller/iot_controller.py
- Violation: Missing one-line docstring for 'get_status' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'power_speaker' too long (15 > 10) (lines 18-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'power_speaker' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_controller/main.py
- Violation: Function 'main' too long (14 > 10) (lines 11-24)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_controller/network/connection.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'connect' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'send' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/with_facade/gui.py
- Violation: Function '__init__' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_ui' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_facade/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/with_facade/iot_facade.py
- Violation: Function 'power_speaker' too long (13 > 10) (lines 15-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'power_speaker' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_facade/main.py
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_facade/network/connection.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'connect' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'send' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/factory_pattern/after.py
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 71)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 81)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'read_factory' too long (13 > 10) (lines 130-142)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (15 > 10) (lines 145-159)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/factory_pattern/before.py
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 71)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 81)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (33 > 10) (lines 85-117)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/factory_pythonic/before.py
- Violation: Function 'do_export' too long (15 > 10) (lines 148-162)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 165)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 165)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/factory_pythonic/with_dataclasses.py
- Violation: Missing type hints on return type in 'prepare_export' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 55)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 65)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 75)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'do_export' too long (11 > 10) (lines 118-128)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 131)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/factory_pythonic/with_protocol.py
- Violation: Missing type hints on return type in 'prepare_export' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 62)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 72)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 79)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 82)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'do_export' too long (15 > 10) (lines 147-161)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 164)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/factory_pythonic/with_tuple.py
- Violation: Missing type hints on return type in 'prepare_export' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 54)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 74)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 77)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'do_export' too long (13 > 10) (lines 100-112)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 115)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/func_v1.py
- Violation: Missing one-line docstring for 'read_greeting' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/func_takeaways/func_v2.py
- Violation: Missing one-line docstring for 'read_greeting' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/func_v3.py
- Violation: Missing one-line docstring for 'read_greeting' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/immutable_examples.py
- Violation: Function 'main' too long (21 > 10) (lines 5-25)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/oop_v1.py
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/oop_v2.py
- Violation: Function 'main' too long (14 > 10) (lines 19-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/1_do_one_thing_after.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 6-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 7)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'validate_card' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 38-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/1_do_one_thing_before.py
- Violation: Function 'validate_card' too long (17 > 10) (lines 16-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'validate_card' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 17)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (11 > 10) (lines 35-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/2_separate_cmd_query.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 6-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 7)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (11 > 10) (lines 37-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/3_keyword_arguments.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 6-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 7)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (15 > 10) (lines 34-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/4_minimal_arguments.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 7-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 8)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'main' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/5_create_use_before.py
- Violation: Missing one-line docstring for 'order_food' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/6_boolean_flag_after.py
- Violation: Missing one-line docstring for 'payout_holiday' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/6_boolean_flag_before.py
- Violation: Function 'take_a_holiday' too long (14 > 10) (lines 23-36)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'take_a_holiday' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/google_python/2_imports/main.py
- Violation: Missing type hints on return type in 'main' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/google_python/2_imports/my_package/my_module.py
- Violation: Missing type hints on return type in 'my_function' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/google_python/3_list_comprehensions.py
- Violation: Missing one-line docstring for 'better' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'what_the' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/google_python/4_default_arguments.py
- Violation: Missing type hints on return type in 'compute_total_price' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'oops' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/google_python/5_properties.py
- Violation: Missing type hints on return type in 'add_item' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (15 > 10) (lines 28-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/google_python/6_getters_setters.py
- Violation: Missing type hints on return type in 'add_item' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'set_payment_status' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (15 > 10) (lines 50-64)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 50)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/google_python/7_lexical_scoping.py
- Violation: Function 'my_function' too long (11 > 10) (lines 4-14)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'my_function' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'my_function' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'internal_function' detected (line 7)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'internal_function' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/google_python/8_exception_handling.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'connect_to_next_port' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/mvc/controller.py
- Violation: Missing type hints on params: event in 'add_task' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'delete_task' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/gui_architecture/mvc/view.py
- Violation: Missing one-line docstring for '__init__' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (24 > 10) (lines 20-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_task' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_task_list' (line 68)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/mvp/presenter.py
- Violation: Missing type hints on params: event in 'handle_add_task' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'handle_delete_task' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/gui_architecture/mvp/view.py
- Violation: Missing type hints on params: event in 'handle_add_task' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'handle_delete_task' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'init_ui' too long (26 > 10) (lines 21-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'init_ui' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_task' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_task_list' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/mvvm/model.py
- Violation: Missing one-line docstring for 'create_model' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/mvvm/viewmodel.py
- Violation: Import not at top of file (line 5)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 6)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 8)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Missing one-line docstring for '__init__' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'on_add_task' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'on_delete_task' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/simple.py
- Violation: Missing one-line docstring for '__init__' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (26 > 10) (lines 27-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'add_task' (line 54)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_select_task' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/office.py
- Violation: Function 'generate_random_team' too long (14 > 10) (lines 20-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'fire_random_employee' too long (13 > 10) (lines 36-48)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/hypothesis_testing/office_before.py
- Violation: Function 'generate_random_team' too long (11 > 10) (lines 20-30)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/hypothesis_testing/strategies.py
- Violation: Function 'main' too long (11 > 10) (lines 5-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/hypothesis_testing/test/generated/test_office_1.py
- Violation: Missing type hints on params: size, return type in 'test_fuzz_generate_random_team' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/test/generated/test_office_2.py
- Violation: Missing type hints on params: team, return type in 'test_fuzz_fire_random_employee' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/test/test_ascii.py
- Violation: Missing type hints on return type in 'test_decode_inverts_encode' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_list_length' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/test/test_office.py
- Violation: Missing type hints on return type in 'test_team_size' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_team_has_ceo' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_fire_employee' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/test/test_office_v1.py
- Violation: Missing type hints on return type in 'test_team_size' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_team_has_ceo' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_fire_employee' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/itertools/iterator_abstraction.py
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/itertools/iterator_basics.py
- Violation: Function 'main' too long (35 > 10) (lines 4-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/itertools/itertools_examples.py
- Violation: Function 'main' too long (54 > 10) (lines 5-58)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/more_code_smells/after.py
- Violation: Function 'register_vehicle' too long (16 > 10) (lines 111-126)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (22 > 10) (lines 139-160)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 139)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/oop_done_well/abuse_after.py
- Violation: Missing type hints on return type in 'main' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/oop_done_well/abuse_before.py
- Violation: Missing type hints on params: cls, return type in '__new__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/oop_done_well/di_before.py
- Violation: Missing one-line docstring for 'order_food' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/partial_functions/strategy_before.py
- Violation: Missing one-line docstring for 'run' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 67-77)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 67)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/partial_functions/strategy_fn.py
- Violation: Missing one-line docstring for 'run' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/partial_functions/strategy_fn_closure.py
- Violation: Missing one-line docstring for 'should_buy_avg_closure' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'should_buy_avg' detected (line 17)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'should_sell_avg_closure' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'should_sell_avg' detected (line 25)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'should_buy_minmax_closure' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'should_buy_minmax' detected (line 33)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'should_sell_minmax_closure' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'should_sell_minmax' detected (line 41)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'run' (line 56)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 66-77)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 66)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/partial_functions/strategy_fn_partial.py
- Violation: Missing one-line docstring for 'run' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pathlib/examples.py
- Violation: Function 'main' too long (70 > 10) (lines 6-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pathlib/pydantic_example.py
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/plugin_system/after/example.py
- Violation: Function 'main' too long (21 > 10) (lines 38-58)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/plugin_system/before/example.py
- Violation: Function 'main' too long (23 > 10) (lines 38-60)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/protocols_abc/abc/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/protocols_abc/abc/main.py
- Violation: Function 'main' too long (32 > 10) (lines 8-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/protocols_abc/protocol/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/protocols_abc/protocol/main.py
- Violation: Function 'main' too long (33 > 10) (lines 13-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pulumi/basic_project/__main__.py
- Violation: Function 'main' too long (32 > 10) (lines 9-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pulumi/cloud_func/functions/main.py
- Violation: Missing type hints on return type in 'name' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'hello_name' too long (11 > 10) (lines 28-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'hello_name' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'hello_name' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pulumi/cloud_run_v2/__main__.py
- Violation: Missing one-line docstring for 'build_image' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_cloud_run_service' too long (22 > 10) (lines 25-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_cloud_run_service' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_noauth_iam_policy' too long (16 > 10) (lines 49-64)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_noauth_iam_policy' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (18 > 10) (lines 67-84)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 67)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pydantic_example/example.py
- Violation: Missing type hints on params: cls, values, return type in 'check_isbn_10_or_13' (line 50)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'isbn_10_valid' too long (16 > 10) (lines 61-76)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: cls, value in 'isbn_10_valid' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Nested function 'char_to_int' detected (line 67)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/python311/classtest.py
- Violation: Missing type hints on return type in 'get_set_delete' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/python311/dijkstra.py
- Violation: Missing one-line docstring for 'min_dist' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'dijkstra' too long (20 > 10) (lines 21-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'dijkstra' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (15 > 10) (lines 43-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/python311/exception_notes.py
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/python311/self_type.py
- Violation: Missing type hints on return type in '__str__' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/01_catch_all_exceptions/after.py
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/01_catch_all_exceptions/before.py
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/02_property/after.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/02_property/before.py
- Violation: Missing type hints on return type in 'main' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/03_function_names/after.py
- Violation: Missing one-line docstring for 'read_age' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'evaluate_age' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/03_function_names/before.py
- Violation: Missing one-line docstring for 'second_step' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'final_step' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/04_keyword_args/after.py
- Violation: Function 'main' too long (11 > 10) (lines 16-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/04_keyword_args/before.py
- Violation: Function 'main' too long (11 > 10) (lines 16-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/05_type_alias/after.py
- Violation: Missing one-line docstring for 'run' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 41-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/05_type_alias/before.py
- Violation: Missing one-line docstring for 'run' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 39-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/06_private/after.py
- Violation: Missing type hints on return type in '__post_init__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (12 > 10) (lines 26-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/06_private/before.py
- Violation: Missing type hints on return type in '__post_init__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (12 > 10) (lines 26-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/07_config_file/after.py
- Violation: Missing type hints on return type in 'load_data' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'train_model' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/07_config_file/before.py
- Violation: Missing type hints on return type in 'load_data' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'train_model' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/08_special_cases/after.py
- Violation: Function 'place_a_guess' too long (13 > 10) (lines 5-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (13 > 10) (lines 20-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/08_special_cases/before.py
- Violation: Function 'place_a_guess' too long (16 > 10) (lines 5-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (13 > 10) (lines 23-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/09_wildcard_imports/after.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/09_wildcard_imports/before.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/10_main_function/after.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/11_subclasses/before.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/12_dep_injection/before.py
- Violation: Missing one-line docstring for 'order_food' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/14_dataclass/after.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/14_dataclass/before.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/15_enums/after.py
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/15_enums/before.py
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/16_static/after.py
- Violation: Missing one-line docstring for 'place_a_guess' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'play' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/16_static/before.py
- Violation: Missing one-line docstring for 'place_a_guess' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'play' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/17_money/after.py
- Violation: Missing one-line docstring for 'order_food' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/17_money/before.py
- Violation: Missing one-line docstring for 'order_food' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/18_localvar/after.py
- Violation: Function 'place_a_guess' too long (11 > 10) (lines 10-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'play' too long (11 > 10) (lines 22-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'play' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'play' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/18_localvar/before.py
- Violation: Function 'place_a_guess' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'play' too long (11 > 10) (lines 23-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'play' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'play' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/19_mightyset/after.py
- Violation: Missing type hints on return type in 'main' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/19_mightyset/before.py
- Violation: Missing one-line docstring for 'detect_positive' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/20_mightydict/after.py
- Violation: Missing type hints on return type in 'add_customer' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/20_mightydict/before.py
- Violation: Missing type hints on return type in 'add_customer' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/21_f_strings/example.py
- Violation: Function 'main' too long (21 > 10) (lines 4-24)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/22_custom_exception/after.py
- Violation: Missing one-line docstring for 'take_holiday' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/23_mightytuple/after.py
- Violation: Function 'main' too long (15 > 10) (lines 12-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/23_mightytuple/before.py
- Violation: Function 'main' too long (19 > 10) (lines 12-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/24_set_dict_comp/after.py
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/24_set_dict_comp/before.py
- Violation: Function 'main' too long (12 > 10) (lines 4-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/25_dict_strategy/after.py
- Violation: Missing one-line docstring for 'main' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/25_dict_strategy/before.py
- Violation: Missing one-line docstring for 'should_buy' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/27_protocol_segregation/after.py
- Violation: Function 'main' too long (20 > 10) (lines 28-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/27_protocol_segregation/before.py
- Violation: Function 'main' too long (20 > 10) (lines 26-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/27_protocol_segregation/iot/service.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'register_device' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/28_func_composition/after.py
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/28_func_composition/before.py
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/29_hungarian/after.py
- Violation: Missing one-line docstring for 'order_food' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/29_hungarian/before.py
- Violation: Missing one-line docstring for 'fn_order_food' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/30_small_exception_blocks/after.py
- Violation: Missing one-line docstring for 'read_int' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'place_a_guess' too long (11 > 10) (lines 13-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 26-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/30_small_exception_blocks/before.py
- Violation: Function 'place_a_guess' too long (15 > 10) (lines 5-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 22-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/32_implicit_false/after.py
- Violation: Missing type hints on return type in 'process' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process_tickets' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/32_implicit_false/before.py
- Violation: Missing type hints on return type in 'process' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process_tickets' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/red_green_refactor/green/test_employee.py
- Violation: Missing type hints on return type in 'setUp' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_returns_a_float' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission_no_hours' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/red_green_refactor/red/test_employee.py
- Violation: Missing type hints on return type in 'setUp' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_returns_a_float' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission_no_hours' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/red_green_refactor/refactor/test_employee.py
- Violation: Missing type hints on return type in 'setUp' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_returns_a_float' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission_no_hours' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'test_employee_payout_commission_disabled' too long (11 > 10) (lines 44-54)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/red_green_refactor/refactor/testing_tips.py
- Violation: Function 'test_employee_attributes' too long (15 > 10) (lines 21-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_employee_attributes' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_returns_a_float' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_with_commission' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_with_commission' (line 48)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission_no_hours' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_commission_disabled' (line 74)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_commission_disabled' (line 74)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/rest_vs_graphql/graphql/app.py
- Violation: Missing type hints on return type in 'graphql_playground' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'graphql_server' too long (11 > 10) (lines 17-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'graphql_server' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'graphql_server' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/rest_vs_graphql/graphql/data.py
- Violation: Missing one-line docstring for 'update_blog' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/rest_vs_graphql/graphql/schema/author.py
- Violation: Missing type hints on params: _ in 'resolve_authors' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: _ in 'resolve_author' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/rest_vs_graphql/graphql/schema/blog.py
- Violation: Missing type hints on params: _ in 'resolve_blogs' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: _ in 'resolve_blog' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: _ in 'resolve_update_blog' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'resolve_blog_author' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/rest_vs_graphql/rest/app.py
- Violation: Missing type hints on return type in 'route_hello_world' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_all_blogs' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_get_blog' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_update_blog' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_all_authors' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_get_author' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/rest_vs_graphql/rest/data.py
- Violation: Missing one-line docstring for 'update_blog' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/slots/slots_class.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_set_delete' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/slots/slots_dataclass.py
- Violation: Missing type hints on return type in 'get_set_delete' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_parameters/before.py
- Violation: Function 'run' too long (11 > 10) (lines 56-66)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (16 > 10) (lines 69-84)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 69)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/strategy_parameters/exchange.py
- Violation: Function 'get_market_data' too long (31 > 10) (lines 28-58)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/strategy_parameters/with_init_args.py
- Violation: Function 'run' too long (11 > 10) (lines 64-74)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (16 > 10) (lines 77-92)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 77)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/strategy_parameters/with_keyword_args.py
- Violation: Function 'run' too long (11 > 10) (lines 58-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (16 > 10) (lines 71-86)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 71)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/strategy_parameters/with_parameters_class.py
- Violation: Function 'run' too long (11 > 10) (lines 66-76)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 66)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (16 > 10) (lines 79-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 79)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/strategy_pythonic/before/main.py
- Violation: Function 'main' too long (11 > 10) (lines 6-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/before/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (16 > 10) (lines 14-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/before/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/classic/main.py
- Violation: Function 'main' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/classic/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 36-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/classic/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/closure_example.py
- Violation: Missing type hints on return type in 'a' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Nested function 'b' detected (line 5)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'b' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/strategy_pythonic/dunder/main.py
- Violation: Function 'main' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/dunder/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 35-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/dunder/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function/main.py
- Violation: Function 'main' too long (12 > 10) (lines 17-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 29-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function2/main.py
- Violation: Function 'main' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function2/support/app.py
- Violation: Missing one-line docstring for 'random_strategy_generator' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'random_strategy' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in '__init__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 36-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function2/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/protocol/main.py
- Violation: Function 'main' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/protocol/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 44-55)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/protocol/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/structural_pattern_matching/example.py
- Violation: Missing one-line docstring for 'run_command_v1' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_command_v2' too long (14 > 10) (lines 22-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run_command_v2' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_command_v3' too long (14 > 10) (lines 38-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run_command_v3' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_command_v4' too long (14 > 10) (lines 62-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run_command_v4' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 78-88)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/testing_theory/testing_example.py
- Violation: Missing one-line docstring for 'add_three_alt' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'multiply_by_two' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/types/example.py
- Violation: Function 'luhn_checksum_with_doc' too long (23 > 10) (lines 4-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: number, return type in 'luhn_checksum_with_doc' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'luhn_checksum_with_doc' (line 4)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Nested function 'digits_of' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on params: nr, return type in 'digits_of' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'luhn_checksum_with_type_hints' too long (12 > 10) (lines 29-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum_with_type_hints' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 30)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 43-54)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: number, return type in 'luhn_checksum' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 44)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on params: nr, return type in 'digits_of' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/types/type_driven_development.py
- Violation: Missing type hints on return type in 'is_eligible_for_bonus' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/unit_testing/after/main.py
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/after/pay/payment.py
- Violation: Missing type hints on return type in 'pay_order' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pay_order' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/after/pay/processor.py
- Violation: Missing one-line docstring for 'charge' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 22-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 23)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'digits_of' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/unit_testing/after/pay/tests/test_payment.py
- Violation: Missing type hints on return type in 'test_pay_order' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_pay_order' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_pay_order_invalid' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_pay_order_invalid' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/after/pay/tests/test_processor.py
- Violation: Missing type hints on return type in 'test_card_number_valid_date' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_card_number_invalid_date' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_card_number_invalid_luhn' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_card_number_valid_luhn' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_charge_card_valid' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_charge_card_invalid' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/unit_testing/after_refactor/main.py
- Violation: Function 'main' too long (12 > 10) (lines 19-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/after_refactor/pay/processor.py
- Violation: Missing one-line docstring for 'charge' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 28-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 29)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'digits_of' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/unit_testing/before/main.py
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/before/pay/payment.py
- Violation: Missing type hints on return type in 'pay_order' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pay_order' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/before/pay/processor.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 17-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 18)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'digits_of' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/apitesting/main.py
- Violation: Missing type hints on return type in 'get_db' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_db' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'startup' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_item' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_item' (line 79)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 91)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/apitesting/main_split.py
- Violation: Missing type hints on return type in 'get_db' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_db' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'startup' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/apitesting/operations.py
- Violation: Missing one-line docstring for 'db_create_item' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'db_update_item' too long (11 > 10) (lines 60-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'db_update_item' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/apitesting/test_api.py
- Violation: Missing type hints on return type in 'override_get_db' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_create_item' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_create_item' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_read_item' too long (15 > 10) (lines 43-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_read_item' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_read_item' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_update_item' too long (11 > 10) (lines 60-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_update_item' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_update_item' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_delete_item' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_delete_item' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/attrs/ecommerce_example_attrs.py
- Violation: Function 'main' too long (34 > 10) (lines 67-100)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 67)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/attrs/ecommerce_example_dataclass.py
- Violation: Missing one-line docstring for '__post_init__' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (34 > 10) (lines 57-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/attrs/ecommerce_example_pydantic.py
- Violation: Function 'main' too long (34 > 10) (lines 46-79)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/1_data_behavior.py
- Violation: Missing one-line docstring for 'get_bmi_category' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_email' too long (14 > 10) (lines 62-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_email' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (32 > 10) (lines 78-109)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 78)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/2_properties.py
- Violation: Missing one-line docstring for 'bmi_category' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_email' too long (15 > 10) (lines 64-78)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_email' (line 64)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (33 > 10) (lines 81-113)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 81)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/3_dependency_injection.py
- Violation: Missing one-line docstring for 'bmi_category' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_email' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (40 > 10) (lines 78-117)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 78)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/4_email_function.py
- Violation: Missing one-line docstring for 'bmi_category' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_email' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (37 > 10) (lines 78-114)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 78)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/5_encapsulation.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/before.py
- Violation: Missing one-line docstring for 'get_bmi_category' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_email' too long (13 > 10) (lines 50-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_email' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (27 > 10) (lines 65-91)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/email_tools/service.py
- Violation: Function 'send_message' too long (11 > 10) (lines 13-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_message' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/email_tools/service_v2.py
- Violation: Missing one-line docstring for 'create_email_message' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'send_email' too long (14 > 10) (lines 14-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_email' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/test_smoke.py
- Violation: Missing one-line docstring for 'test_examples_importable' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_func.py
- Violation: Missing one-line docstring for 'with_logging' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 9)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'benchmark' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 19)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_functools_wrap.py
- Violation: Missing one-line docstring for 'with_logging' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 11)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'benchmark' too long (11 > 10) (lines 20-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'benchmark' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 22)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_pass_obj.py
- Violation: Function 'with_logging' too long (12 > 10) (lines 11-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'with_logging' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'with_logging' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 12)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'decorator' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 14)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'benchmark' too long (11 > 10) (lines 25-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'benchmark' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 27)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_pass_obj_partial.py
- Violation: Missing one-line docstring for 'with_logging' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 13)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'benchmark' too long (11 > 10) (lines 22-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'benchmark' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 24)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_pattern_call.py
- Violation: Missing one-line docstring for '__call__' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_pattern_classic.py
- Violation: Missing one-line docstring for 'is_prime' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'execute' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'execute' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/doc/src/better_doc with_docstrings.py
- Violation: Missing type hints on params: initial_balance in '__init__' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'deposit' (line 30)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'withdraw' too long (17 > 10) (lines 41-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'withdraw' (line 41)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'transfer' too long (22 > 10) (lines 59-80)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'transfer' (line 59)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function '_sufficient_balance' too long (15 > 10) (lines 82-96)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in '_sufficient_balance' (line 82)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'balance' (line 99)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'transaction_history' (line 110)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing one-line docstring for 'main' (line 122)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/doc/src/better_doc.py
- Violation: Missing type hints on params: initial_balance in '__init__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: amount in 'deposit' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: amount in 'withdraw' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'withdraw' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: other, amount in 'transfer' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'transfer' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: amount in '_sufficient_balance' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/c1_after.py
- Violation: Nested function 'validator' detected (line 9)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/c1_before.py
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/c2_after.py
- Violation: Missing one-line docstring for 'create_payment' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/dunder/c2_before.py
- Violation: Missing type hints on params: cls, return type in '__new__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/dunder/c3_after.py
- Violation: Missing one-line docstring for 'main' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/c3_before.py
- Violation: Missing type hints on return type in '__repr__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/p2_emulate_custom_types.py
- Violation: Function 'main' too long (17 > 10) (lines 47-63)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/p3_operator_overloading.py
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/p4_context_manager.py
- Violation: Missing type hints on params: host, username, password, return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__enter__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: exc_type, exc_val, exc_tb, return type in '__exit__' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/fastapi-router/api/__main__.py
- Violation: Missing one-line docstring for 'build_image' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_cloud_run_service' too long (22 > 10) (lines 29-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_cloud_run_service' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_noauth_iam_policy' too long (16 > 10) (lines 53-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_noauth_iam_policy' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (20 > 10) (lines 71-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 71)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/db/automation/run.py
- Violation: Function 'prepare_virtual_environment' too long (23 > 10) (lines 16-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'prepare_virtual_environment' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_automations' too long (29 > 10) (lines 41-69)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run_automations' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/db/automations.py
- Violation: Missing one-line docstring for 'create_db_automation' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_db_automation' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/db/core.py
- Violation: Missing one-line docstring for 'get_db' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/db/items.py
- Violation: Missing one-line docstring for 'create_db_item' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_db_item' too long (12 > 10) (lines 45-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_db_item' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/routers/automations.py
- Violation: Missing one-line docstring for 'read_automation' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_automation' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/routers/items.py
- Violation: Missing one-line docstring for 'read_item' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'read_item_automations' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_item' too long (11 > 10) (lines 60-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_item' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 75)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/code_runner/main.py
- Violation: Function 'run_code' too long (16 > 10) (lines 7-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run_code' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run_code' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi/2_creating_get_route_query.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 54-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 60)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/fastapi/3_more_routing.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 50-71)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 56)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_item' (line 75)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (20 > 10) (lines 84-103)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update' (line 84)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 107)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi/4_validation_with_type_hints.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 54-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 60)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_item' (line 79)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (20 > 10) (lines 88-107)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 88)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 88)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 111)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi/5_validation_with_Query_and_Path.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 50-71)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 56)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_item' (line 75)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (20 > 10) (lines 86-105)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 86)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 86)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 109)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi/6_adding_openapi_documentation.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 63-84)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 69)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_item' (line 88)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (38 > 10) (lines 105-142)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 105)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 105)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 146)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funclass/src/classes.py
- Violation: Missing one-line docstring for 'transfer' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (16 > 10) (lines 55-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funclass/src/functions.py
- Violation: Function 'cumulative_count' too long (14 > 10) (lines 13-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'cumulative_count' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'show_frequencies' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/observer_fn.py
- Violation: Missing type hints on return type in 'notify' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/funcpatterns/observer_oo.py
- Violation: Missing type hints on return type in 'attach' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'detach' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'notify' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/strategy_fn.py
- Violation: Missing one-line docstring for 'bubble_sort' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort' too long (14 > 10) (lines 16-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'context' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/strategy_fn_partial.py
- Violation: Missing one-line docstring for 'bubble_sort' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort' too long (14 > 10) (lines 17-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'context' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/strategy_oo.py
- Violation: Missing one-line docstring for 'sort' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'sort' too long (14 > 10) (lines 24-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'sort' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_strategy' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'execute' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/template_method_fn.py
- Violation: Function 'template_method' too long (13 > 10) (lines 17-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'template_method' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/template_method_fn_ret.py
- Violation: Function 'base_template_method' too long (17 > 10) (lines 17-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'base_template_method' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'base_template_method' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'template_method' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'template_method' too long (11 > 10) (lines 21-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'template_method' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/template_method_oo.py
- Violation: Missing one-line docstring for 'template_method' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/after.py
- Violation: Missing type hints on return type in '__init__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (19 > 10) (lines 26-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/before.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (19 > 10) (lines 29-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/constrained.py
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/upper_bound_after.py
- Violation: Function 'main' too long (15 > 10) (lines 42-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/upper_bound_before.py
- Violation: Function 'main' too long (15 > 10) (lines 47-61)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/gildedrose/after/gilded_rose.py
- Violation: Missing one-line docstring for 'update_quality' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update_quality_single' (line 84)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_quality_single' (line 84)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/gildedrose/after/tests/test_aged_brie.py
- Violation: Missing type hints on return type in 'test_aged_brie_increases_quality' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/after/tests/test_backstage.py
- Violation: Missing type hints on return type in 'test_backstage_passes_increase_quality' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_backstage_passes_increase_quality_by_2_when_sell_in_is_10_or_less' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_backstage_passes_increase_quality_by_3_when_sell_in_is_5_or_less' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_backstage_passes_quality_is_0_when_sell_in_is_0' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/after/tests/test_conjured.py
- Violation: Missing type hints on return type in 'test_conjured_degrades_twice_as_fast' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/after/tests/test_general.py
- Violation: Missing type hints on return type in 'test_item_doesnt_change_name' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_sell_in_decreases' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_quality_decreases' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_quality_is_never_negative' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_quality_is_never_more_than_50' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_quality_degrades_twice_as_fast_after_sell_in' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/after/tests/test_sulfuras.py
- Violation: Missing type hints on return type in 'test_item_sulfuras_sell_in_doesnt_decrease' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_sulfuras_quality_doesnt_decrease' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/before/gilded_rose.py
- Violation: Function 'update_quality' too long (29 > 10) (lines 6-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update_quality' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_quality' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/gildedrose/before/tests/test_general.py
- Violation: Missing type hints on return type in 'test_fixme' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/01-creator_after.py
- Violation: Missing type hints on return type in 'add_line_item' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/01-creator_before.py
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/02-information_expert_after.py
- Violation: Function 'main' too long (15 > 10) (lines 35-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/02-information_expert_before.py
- Violation: Missing one-line docstring for 'main' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/03-controller_after.py
- Violation: Missing type hints on return type in '__str__' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__repr__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (30 > 10) (lines 57-86)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_product' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 95)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_products_list' (line 99)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'bind_add_product' (line 107)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_del_product' (line 110)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 115)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'add_product' (line 122)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_product' (line 122)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'delete_product' (line 129)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/03-controller_before.py
- Violation: Missing type hints on return type in '__str__' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__repr__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (32 > 10) (lines 56-87)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 56)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_product' (line 89)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_product' (line 89)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'delete_product' (line 96)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_select_product' (line 104)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 107)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_products_list' (line 111)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/04-protected_variation_after.py
- Violation: Missing type hints on return type in '__str__' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__repr__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_add_product' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_del_product' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update_products_list' (line 53)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (30 > 10) (lines 65-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_product' (line 100)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 103)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_products_list' (line 107)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'bind_add_product' (line 115)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_del_product' (line 118)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 123)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'add_product' (line 130)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_product' (line 130)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'delete_product' (line 137)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/04-protected_variation_before.py
- Violation: Missing type hints on return type in '__str__' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__repr__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (30 > 10) (lines 57-86)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_product' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 95)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_products_list' (line 99)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'bind_add_product' (line 107)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_del_product' (line 110)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 115)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'add_product' (line 122)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_product' (line 122)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'delete_product' (line 129)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/05-indirection_after.py
- Violation: Missing type hints on return type in 'get_discount' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (11 > 10) (lines 50-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/05-indirection_before.py
- Violation: Missing one-line docstring for 'main' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/06-low_coupling_after.py
- Violation: Function 'main' too long (20 > 10) (lines 77-96)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 77)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/06-low_coupling_before.py
- Violation: Function 'main' too long (20 > 10) (lines 65-84)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/07-high_cohesion_after.py
- Violation: Missing type hints on return type in 'print' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'generate_vehicle_license' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'register_vehicle' (line 74)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/07-high_cohesion_before.py
- Violation: Function 'register_vehicle' too long (26 > 10) (lines 30-55)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'register_vehicle' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/08-polymorphism_after.py
- Violation: Missing type hints on return type in 'apply_conversion' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'apply_conversion' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (11 > 10) (lines 52-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/08-polymorphism_before.py
- Violation: Function 'convert' too long (13 > 10) (lines 19-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'convert' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (11 > 10) (lines 34-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/09-pure_fabrication_after.py
- Violation: Function 'main' too long (12 > 10) (lines 51-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/09-pure_fabrication_before.py
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/aiohttp_example.py
- Violation: Function 'main' too long (20 > 10) (lines 31-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/http2test.py
- Violation: Missing type hints on return type in 'fetch' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'fetch_multiple' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'measure_time' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/httpx_client_example.py
- Violation: Function 'main' too long (20 > 10) (lines 31-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/httpx_example.py
- Violation: Function 'main' too long (19 > 10) (lines 31-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/httpx_example_async.py
- Violation: Missing type hints on return type in 'fetch_post' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'fetch_put' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'fetch_delete' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (19 > 10) (lines 32-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/requests_example.py
- Violation: Function 'main' too long (19 > 10) (lines 31-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/requests_session_example.py
- Violation: Function 'main' too long (20 > 10) (lines 31-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/langchain/api_chain.py
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/langchain/main.py
- Violation: Function 'main' too long (27 > 10) (lines 36-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/logging/logging_formatting.py
- Violation: Function 'main' too long (13 > 10) (lines 5-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/logging/logging_papertrail.py
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/logging/logging_to_console.py
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/logging/logging_to_file.py
- Violation: Function 'main' too long (14 > 10) (lines 5-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/mbtesting/order_error.py
- Violation: Missing one-line docstring for 'update_li_quantity' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/mbtesting/test_order.py
- Violation: Missing one-line docstring for 'test_order' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'test_remove_line_item' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'test_update_li_quantity' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/monad/endofunctor.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'map' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'map' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/monad/functor.py
- Violation: Function 'main' too long (14 > 10) (lines 21-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/monad/maybe_railroad.py
- Violation: Function 'main' too long (17 > 10) (lines 41-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/monad/maybe_railroad_v2.py
- Violation: Missing one-line docstring for 'maybe' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 22)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (17 > 10) (lines 52-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/monad/monad.py
- Violation: Function 'main' too long (17 > 10) (lines 28-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/money/money.py
- Violation: Missing type hints on params: cls in 'mint' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (21 > 10) (lines 32-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/money/money_numpy.py
- Violation: Missing type hints on params: cls in 'mint' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (21 > 10) (lines 33-53)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/money/perform.py
- Violation: Missing one-line docstring for 'test_large_float' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (16 > 10) (lines 48-63)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/money/precision.py
- Violation: Function 'main' too long (21 > 10) (lines 9-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/openai/app.py
- Violation: Missing one-line docstring for 'display_widgets' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'extract_code' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'choose_voice' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'choose_voice' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (34 > 10) (lines 46-79)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/openai/explainer.py
- Violation: Missing one-line docstring for 'send_question' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/openai/text_to_speech.py
- Violation: Function 'convert_text_to_mp3' too long (30 > 10) (lines 31-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'convert_text_to_mp3' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/orm.py
- Violation: Missing one-line docstring for '__repr__' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for '__repr__' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (23 > 10) (lines 61-83)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/raw_sql.py
- Violation: Function 'main' too long (23 > 10) (lines 5-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/raw_sql_file.py
- Violation: Function 'main' too long (15 > 10) (lines 11-25)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/raw_sql_placeholders.py
- Violation: Function 'main' too long (25 > 10) (lines 5-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/sql_query_builer.py
- Violation: Function 'main' too long (29 > 10) (lines 7-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/package/app/idgenerator/src/idgenerator.py
- Violation: Function 'generate_password' too long (22 > 10) (lines 10-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'generate_password' (line 10)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'generate_object_id' too long (12 > 10) (lines 63-74)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'generate_object_id' (line 63)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2023/package/app/idgenerator/src/utils.py
- Violation: Missing one-line docstring for 'luhn_checksum' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/package/app/idgenerator/test/test_idgenerator.py
- Violation: Missing one-line docstring for 'test_generate_password' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_generate_guid' too long (11 > 10) (lines 25-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'test_generate_guid' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandas/categorical_type.py
- Violation: Function 'main' too long (27 > 10) (lines 39-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandas/general_pandas_types.py
- Violation: Function 'main' too long (39 > 10) (lines 22-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandas/pandera_validation.py
- Violation: Function 'main' too long (46 > 10) (lines 23-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandera/pa_validation_decorator.py
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandera/pa_validation_schema_inference.py
- Violation: Function 'main' too long (15 > 10) (lines 13-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandera/pa_validation_type_hints.py
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/poetry/app/idgenerator_test/src/idgenerator.py
- Violation: Function 'generate_password' too long (22 > 10) (lines 10-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'generate_password' (line 10)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'generate_object_id' too long (12 > 10) (lines 63-74)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'generate_object_id' (line 63)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2023/poetry/app/idgenerator_test/src/utils.py
- Violation: Missing one-line docstring for 'luhn_checksum' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/poetry/app/idgenerator_test/test/test_idgenerator.py
- Violation: Missing one-line docstring for 'test_generate_password' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_generate_guid' too long (11 > 10) (lines 25-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'test_generate_guid' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/rust/python/iot.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'status' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'status' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: name, ip, port, return type in 'connect' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: message, return type in 'send' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'receive' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: name, ip, port, return type in 'connect' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: message, return type in 'send' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'receive' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: connection, return type in '__init__' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: name, ip, port, return type in 'connect' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 62)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: message, return type in 'send' (line 65)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'receive' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/rust/python/user.py
- Violation: Missing type hints on params: name, age, return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: message, return type in 'send_email' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/shellroast/after/src/main.py
- Violation: Function 'process_hash' too long (11 > 10) (lines 68-78)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_hash' (line 68)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'process_decode' too long (11 > 10) (lines 81-91)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_decode' (line 81)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'process_encode' too long (11 > 10) (lines 94-104)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_encode' (line 94)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 107)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/shellroast/after/src/shell/core.py
- Violation: Function 'parse_command_string' too long (13 > 10) (lines 20-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'parse_command_string' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/shellroast/before/src/UtilPackage/EncodingApi.py
- Violation: Function 'EncodingManager' too long (18 > 10) (lines 6-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'EncodingManager' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'Func_' detected (line 10)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'Func_' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'Func_' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'Func_' detected (line 19)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'Func_' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/shellroast/before/src/UtilPackage/HashingApi.py
- Violation: Missing one-line docstring for 'Hasher' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/shellroast/before/src/UtilPackage/Shell.py
- Violation: Missing type hints on return type in '__repr__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'getArgStr' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__str__' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'shellInput' too long (14 > 10) (lines 24-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'parseCmd' too long (12 > 10) (lines 39-50)
  - Minimal fix: Split into focused helpers; use early returns.
### 2023/shellroast/before/src/UtilPackage/UtilFuncs.py
- Violation: Missing type hints on return type in 'TestFunction' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/shellroast/before/src/main.py
- Violation: Function '__init__' too long (17 > 10) (lines 46-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'hashDoc' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'DeDoc' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'EnDoc' (line 72)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'Encode' too long (15 > 10) (lines 76-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: Text, EncoderName, return type in 'Encode' (line 76)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'Encode' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'Decode' too long (15 > 10) (lines 92-106)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: Text, DecoderName, return type in 'Decode' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'Decode' (line 92)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: Text, HasherName, return type in 'hashVal' (line 108)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'hashVal' (line 108)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'showFuncs' (line 119)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: Text, return type in 'SetText' (line 124)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'Help' too long (11 > 10) (lines 133-143)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'Help' (line 133)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'Help' (line 133)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'execute' too long (12 > 10) (lines 145-156)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run' (line 158)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 170)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/state/classic.py
- Violation: Missing type hints on return type in 'edit' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'show_content' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 54)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 63)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 66)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 74)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_state' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 81)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 84)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 87)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'show_content' (line 90)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 94)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/strict/1_after.py
- Violation: Function 'generate_breadcrumbs' too long (11 > 10) (lines 27-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_breadcrumbs' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (20 > 10) (lines 40-59)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/strict/1_before.py
- Violation: Function 'generate_breadcrumbs' too long (16 > 10) (lines 27-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_breadcrumbs' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (20 > 10) (lines 45-64)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/strict/2_after.py
- Violation: Missing one-line docstring for 'to_uri' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/strict/2_before.py
- Violation: Function 'to_uri' too long (14 > 10) (lines 18-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'to_uri' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/apidesign/db.py
- Violation: Missing one-line docstring for 'validate_custom_data' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_item' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_custom_data' too long (12 > 10) (lines 41-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_custom_data' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'dict' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/apidesign/main.py
- Violation: Missing one-line docstring for 'get_db' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_user' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_user' (line 71)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_user' (line 82)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/asyncio_dive/async_api.py
- Violation: Missing one-line docstring for 'route' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 19)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'handle' too long (18 > 10) (lines 27-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'handle' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for '__init__' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'start' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'accept_connections' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for '__init__' (line 80)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'process_request' too long (23 > 10) (lines 87-109)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_request' (line 87)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'read_headers' (line 111)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'add_book' (line 143)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'add_movie' (line 154)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (14 > 10) (lines 186-199)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 186)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/asyncio_dive/async_api_client.py
- Violation: Missing one-line docstring for 'add_book' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'add_movie' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (13 > 10) (lines 46-58)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/asyncio_dive/async_server.py
- Violation: Missing one-line docstring for 'start' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'accept_connections' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'handle_request' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_path' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'generate_response' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/asyncio_dive/sync_server.py
- Violation: Missing one-line docstring for 'start' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'accept_connections' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_path' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'generate_response' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/asyncio_dive/test_server.py
- Violation: Missing one-line docstring for 'main' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/badoo/3_inheritance_after.py
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/badoo/3_inheritance_before.py
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/badoo/6_get_set_after.py
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/badoo/6_get_set_before.py
- Violation: Missing one-line docstring for 'main' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/badoo/7_mixins_after.py
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/badoo/7_mixins_after_2.py
- Violation: Missing one-line docstring for 'main' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/badoo/7_mixins_before.py
- Violation: Missing one-line docstring for 'main' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/build_deploy_host_backend/skypulse/alembic/env.py
- Violation: Function 'run_migrations_offline' too long (22 > 10) (lines 36-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'run_migrations_offline' (line 36)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'run_async_migrations' too long (16 > 10) (lines 67-82)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'run_async_migrations' (line 67)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2024/build_deploy_host_backend/skypulse/alembic/versions/1d6ef8d6c1cf_add_city_and_weather_tables.py
- Violation: Function 'upgrade' too long (28 > 10) (lines 24-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'upgrade' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'downgrade' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/build_deploy_host_backend/skypulse/app/api/routes/cities.py
- Violation: Missing one-line docstring for 'create_city' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_cities' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_city' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/build_deploy_host_backend/skypulse/app/api/routes/weathers.py
- Violation: Missing one-line docstring for 'get_weather' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_weather' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_weathers' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_weather' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_weather' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/build_deploy_host_backend/skypulse/app/crud/cities.py
- Violation: Missing one-line docstring for 'create_city' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_city' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/build_deploy_host_backend/skypulse/app/crud/weathers.py
- Violation: Missing one-line docstring for 'get_weather' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_weather' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_weather' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/build_deploy_host_backend/skypulse/app/database/session.py
- Violation: Missing one-line docstring for 'close' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'connect' too long (11 > 10) (lines 35-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'connect' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'session' too long (14 > 10) (lines 48-61)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'session' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/build_deploy_host_backend/skypulse/app/database/tables.py
- Violation: Missing one-line docstring for 'create_tables' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/build_deploy_host_backend/skypulse/app/exceptions/exceptions.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/build_deploy_host_backend/skypulse/app/main.py
- Violation: Multi-line docstring in 'lifespan' (line 25)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'create_exception_handler' too long (13 > 10) (lines 41-53)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_exception_handler' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'exception_handler' detected (line 42)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'exception_handler' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/burn/clean_vat.py
- Violation: Function 'clean_vat_id' too long (13 > 10) (lines 4-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'clean_vat_id' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/burn/config_loader.py
- Violation: Missing one-line docstring for 'load_config' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/burn/stripe_api_helpers.py
- Violation: Function 'get_application_fee' too long (13 > 10) (lines 20-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_application_fee' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'construct_invoice_data_from_stripe' too long (23 > 10) (lines 35-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'construct_invoice_data_from_stripe' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'construct_invoice_data_from_stripe_with_errors' too long (31 > 10) (lines 60-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'construct_invoice_data_from_stripe_with_errors' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/burn/stripe_api_helpers_pydantic.py
- Violation: Function 'get_application_fee' too long (13 > 10) (lines 29-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_application_fee' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'construct_invoice_data_from_stripe' too long (23 > 10) (lines 44-66)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'construct_invoice_data_from_stripe' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/after/invoices.py
- Violation: Function 'create_and_send_invoice' too long (14 > 10) (lines 43-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_and_send_invoice' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'book_invoice' too long (29 > 10) (lines 59-87)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'book_invoice' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'book_invoice' (line 59)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_mb_invoice' too long (27 > 10) (lines 90-116)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'create_mb_invoice' (line 90)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_mb_invoice' (line 90)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'send_mb_invoice' (line 119)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'send_mb_invoice' (line 119)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'book_invoice_payment' too long (17 > 10) (lines 127-143)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'book_invoice_payment' (line 127)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_financial_statement' too long (21 > 10) (lines 146-166)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_financial_statement' (line 146)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'book_payment' (line 169)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'book_payment' (line 169)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/after/main.py
- Violation: Missing one-line docstring for 'create_invoice' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (16 > 10) (lines 29-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/after/moneybird.py
- Violation: Function 'post_moneybird_request' too long (18 > 10) (lines 18-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'post_moneybird_request' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/after/stripe_api_helpers.py
- Violation: Missing one-line docstring for 'get_successful_payment_intents' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'get_application_fee' too long (11 > 10) (lines 30-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_application_fee' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'construct_invoice_data_from_stripe' too long (19 > 10) (lines 43-61)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'construct_invoice_data_from_stripe' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/after/tests/test_smoke.py
- Violation: Function 'test_create_invoice_happy_path' too long (24 > 10) (lines 8-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: monkeypatch in 'test_create_invoice_happy_path' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_create_invoice_happy_path' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'fake_create_and_send' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'test_get_successful_payment_intents_filters' too long (19 > 10) (lines 34-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: monkeypatch in 'test_get_successful_payment_intents_filters' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_get_successful_payment_intents_filters' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'fake_list' detected (line 37)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'fake_list' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'fake_list' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/before/invoices.py
- Violation: Function 'create_mb_invoice' too long (23 > 10) (lines 45-67)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'create_mb_invoice' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_mb_invoice' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'send_mb_invoice' (line 70)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'send_mb_invoice' (line 70)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_financial_statement' too long (18 > 10) (lines 78-95)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'create_financial_statement' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_financial_statement' (line 78)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_and_send_invoice' too long (46 > 10) (lines 98-143)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'create_and_send_invoice' (line 98)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_and_send_invoice' (line 98)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'book_invoice_payment' too long (17 > 10) (lines 146-162)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'book_invoice_payment' (line 146)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'book_payment' (line 165)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'book_payment' (line 165)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/before/main.py
- Violation: Function 'main' too long (19 > 10) (lines 12-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/before/moneybird.py
- Violation: Function 'post_moneybird_request' too long (18 > 10) (lines 18-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'post_moneybird_request' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/before/processing.py
- Violation: Missing one-line docstring for 'can_process_pi' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_successful_payment_intents' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'construct_invoice_data_from_stripe' too long (27 > 10) (lines 33-59)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'construct_invoice_data_from_stripe' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/clean_code/before/tests/test_smoke.py
- Violation: Import not at top of file (line 24)
  - Minimal fix: Move imports above executable statements (keep module imports together).
### 2024/dataroast/after/src/commands/command.py
- Violation: Function 'from_string' too long (19 > 10) (lines 14-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'from_string' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/after/src/commands/drop_file.py
- Violation: Missing one-line docstring for 'drop_file' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/after/src/commands/import_df.py
- Violation: Missing one-line docstring for 'import_df' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/after/src/commands/merge.py
- Violation: Function 'merge' too long (33 > 10) (lines 11-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'merge' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/after/src/commands/show_data.py
- Violation: Missing one-line docstring for 'show_data' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/after/src/commands/show_files.py
- Violation: Missing one-line docstring for 'show_files' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/after/src/events.py
- Violation: Missing one-line docstring for 'register_event' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'raise_event' too long (11 > 10) (lines 20-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'raise_event' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/after/src/shell.py
- Violation: Missing type hints on return type in 'run' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/after/tests/commands/test_show_files.py
- Violation: Function 'test_show_files' too long (17 > 10) (lines 8-24)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: capsys, return type in 'test_show_files' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_show_files' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/after/tests/test_events.py
- Violation: Missing one-line docstring for 'test_multiple_listeners_registered' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/before/src/commands/command_base.py
- Violation: Missing type hints on return type in 'execute' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/dataroast/before/src/commands/drop_file.py
- Violation: Missing type hints on return type in 'validate_data_exists' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'execute' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/dataroast/before/src/commands/exit.py
- Violation: Missing type hints on return type in 'execute' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/dataroast/before/src/commands/factory.py
- Violation: Missing one-line docstring for 'generate_cmd_and_args' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/before/src/commands/import_df.py
- Violation: Missing type hints on params: cls, value, return type in 'validate_path' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'execute' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/dataroast/before/src/commands/merge.py
- Violation: Missing type hints on params: cls, value, return type in 'validate_cols' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'validate_cols' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'validate_file_exists' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'validate_file_exists' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'validate_cols_exist' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'validate_cols_exist' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'set_cols' (line 50)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'set_cols' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'execute' too long (25 > 10) (lines 59-83)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'execute' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'execute' (line 59)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/before/src/commands/show_cols.py
- Violation: Missing type hints on return type in 'validate_data_exists' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'execute' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/dataroast/before/src/commands/show_data.py
- Violation: Missing type hints on return type in 'validate_data_exists' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'validate_num' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'execute' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/dataroast/before/src/commands/show_files.py
- Violation: Missing type hints on return type in 'execute' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'execute' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/before/src/commands/validations.py
- Violation: Missing one-line docstring for 'cols_exists_in_dataframe' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/before/src/controller/controller.py
- Violation: Missing type hints on params: model in '__init__' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/dataroast/before/src/controller/events.py
- Violation: Missing type hints on return type in 'clear_events' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'register_event' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'register_event' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event_args, return type in 'raise_event' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'raise_event' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/before/src/controller/shell_controller.py
- Violation: Missing type hints on params: model in '__init__' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dataroast/before/src/model/model.py
- Violation: Missing type hints on return type in 'create' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'delete' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/dataroast/before/src/view/shell_view.py
- Violation: Missing one-line docstring for '_parse_commands' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'run' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: message, return type in 'display_message' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/dataroast/before/src/view/view.py
- Violation: Missing type hints on return type in 'run' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'display_message' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/debug_fastapi/src/payment_processor.py
- Violation: Missing one-line docstring for 'process_payment' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'calculate_discounted_price' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/debug_fastapi/src/repository.py
- Violation: Function 'get_resource' too long (13 > 10) (lines 14-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_resource' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_resources' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_resource' too long (17 > 10) (lines 39-55)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_resource' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_resource' too long (12 > 10) (lines 58-69)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_resource' (line 58)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/debug_fastapi/src/routers/customers.py
- Violation: Missing one-line docstring for 'get_customers' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_customer' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_customer' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/debug_fastapi/src/routers/payments.py
- Violation: Missing one-line docstring for 'make_payment' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dependency_injection/fastapi_example.py
- Violation: Missing one-line docstring for 'get_db' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_blog' (line 66)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_blog' (line 83)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_blog' (line 95)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (25 > 10) (lines 104-128)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 104)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/dependency_injection/inject_example.py
- Violation: Missing one-line docstring for 'create_new' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update' (line 58)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_blog' (line 111)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'init' (line 127)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'configure' detected (line 128)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (30 > 10) (lines 136-165)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 136)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/__main__.py
- Violation: Function 'cli' too long (27 > 10) (lines 25-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'cli' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'cli' (line 25)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2024/duplication/after/bragir/audio/chunking.py
- Violation: Function 'chunk_audio' too long (29 > 10) (lines 11-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chunk_audio' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/audio/grouping.py
- Violation: Missing one-line docstring for 'combine' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'group_audio_segments' too long (35 > 10) (lines 17-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'group_audio_segments' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/client.py
- Violation: Function 'initiate_client' too long (13 > 10) (lines 8-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'initiate_client' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'check_validity' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/commands.py
- Violation: Function 'transcribe' too long (15 > 10) (lines 28-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'transcribe' (line 28)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'translate' too long (24 > 10) (lines 59-82)
  - Minimal fix: Split into focused helpers; use early returns.
### 2024/duplication/after/bragir/config.py
- Violation: Missing type hints on return type in 'create_config_file' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_config_file' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'read_config' too long (22 > 10) (lines 69-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'read_config' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/directory.py
- Violation: Function 'get_files' too long (16 > 10) (lines 12-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_files' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/file.py
- Violation: Missing type hints on return type in 'read_file' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_file' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'chunk_content_into_srt_parts' too long (24 > 10) (lines 43-66)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chunk_content_into_srt_parts' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'get_breakpoints' too long (26 > 10) (lines 69-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_breakpoints' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'chunk_content' (line 97)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'construct_target_files_for_path' too long (21 > 10) (lines 105-125)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'construct_target_files_for_path' (line 105)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'process_files' (line 128)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'process_file' too long (15 > 10) (lines 136-150)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_file' (line 136)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'remove_files' too long (14 > 10) (lines 153-166)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'remove_files' (line 153)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'remove_files' (line 153)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/files/operations.py
- Violation: Missing type hints on return type in 'read_file' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_file' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/duplication/after/bragir/languages.py
- Violation: Missing type hints on return type in 'parse_languages' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'parse_languages' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/path.py
- Violation: Missing one-line docstring for 'get_target_path' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/srt/writer.py
- Violation: Function 'write_srt_to_file' too long (16 > 10) (lines 10-25)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'write_srt_to_file' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/time.py
- Violation: Missing one-line docstring for 'to_timestamp' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'to_timedelta' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_timestamps' too long (16 > 10) (lines 31-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_timestamps' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/timer.py
- Violation: Missing one-line docstring for 'timing_decorator' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 8)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/tracing/stratergies.py
- Violation: Missing type hints on return type in 'setup_logging' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/duplication/after/bragir/transcription/__init__.py
- Violation: Missing one-line docstring for 'transcribe_audio' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'transcribe_file' too long (17 > 10) (lines 23-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'transcribe_file' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/after/bragir/translation/__init__.py
- Violation: Function 'split_by_breakpoints' too long (19 > 10) (lines 10-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'split_by_breakpoints' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'translate_content' too long (13 > 10) (lines 31-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'translate_content' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'translate_srt' too long (26 > 10) (lines 47-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'translate_srt' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/basic_duplication_after.py
- Violation: Function 'main' too long (13 > 10) (lines 36-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/basic_duplication_after_v2.py
- Violation: Function 'main' too long (13 > 10) (lines 36-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/basic_duplication_after_v3.py
- Violation: Function 'calculate_any_volume' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'calculate_any_volume' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (13 > 10) (lines 24-36)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/basic_duplication_before.py
- Violation: Function 'main' too long (13 > 10) (lines 35-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/__main__.py
- Violation: Function 'cli' too long (27 > 10) (lines 25-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'cli' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'cli' (line 25)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2024/duplication/before/bragir/audio/chunking.py
- Violation: Function 'chunk_audio' too long (29 > 10) (lines 11-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chunk_audio' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/audio/grouping.py
- Violation: Missing one-line docstring for 'combine' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'group_audio_segments' too long (35 > 10) (lines 17-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'group_audio_segments' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/client.py
- Violation: Function 'initiate_client' too long (13 > 10) (lines 8-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'initiate_client' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'check_validity' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/commands.py
- Violation: Function 'transcribe' too long (47 > 10) (lines 36-82)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'transcribe' (line 36)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'translate' too long (70 > 10) (lines 100-169)
  - Minimal fix: Split into focused helpers; use early returns.
### 2024/duplication/before/bragir/config.py
- Violation: Missing type hints on return type in 'create_config_file' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_config_file' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'read_config' too long (22 > 10) (lines 69-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'read_config' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/directory.py
- Violation: Function 'get_files_in_directory' too long (11 > 10) (lines 8-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_files_in_directory' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/file.py
- Violation: Missing type hints on return type in 'read_file' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_file' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'chunk_content_into_srt_parts' too long (24 > 10) (lines 43-66)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chunk_content_into_srt_parts' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'get_breakpoints' too long (26 > 10) (lines 69-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_breakpoints' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'chunk_content' (line 97)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'construct_target_files_for_path' too long (21 > 10) (lines 105-125)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'construct_target_files_for_path' (line 105)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'process_files' (line 128)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'process_file' too long (15 > 10) (lines 136-150)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_file' (line 136)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'remove_files' too long (14 > 10) (lines 153-166)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'remove_files' (line 153)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'remove_files' (line 153)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/files/operations.py
- Violation: Missing type hints on return type in 'read_file' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_file' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/duplication/before/bragir/languages.py
- Violation: Missing type hints on return type in 'parse_languages' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'parse_languages' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/path.py
- Violation: Missing one-line docstring for 'get_target_path' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/time.py
- Violation: Missing one-line docstring for 'to_timestamp' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'to_timedelta' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_timestamps' too long (16 > 10) (lines 31-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_timestamps' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/timer.py
- Violation: Missing one-line docstring for 'timing_decorator' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 8)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/tracing/stratergies.py
- Violation: Missing type hints on return type in 'setup_logging' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/duplication/before/bragir/transcription/__init__.py
- Violation: Missing one-line docstring for 'transcribe_audio' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'transcribe_file' too long (17 > 10) (lines 23-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'transcribe_file' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/before/bragir/translation/__init__.py
- Violation: Function 'split_by_breakpoints' too long (19 > 10) (lines 10-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'split_by_breakpoints' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'translate_content' too long (13 > 10) (lines 31-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'translate_content' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'translate_srt' too long (26 > 10) (lines 47-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'translate_srt' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/obvious_duplication_after.py
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/duplication/obvious_duplication_before.py
- Violation: Function 'main' too long (12 > 10) (lines 4-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/0_before.py
- Violation: Function 'bubble_sort' too long (12 > 10) (lines 4-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'bubble_sort' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'do_operations' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/1_recursion.py
- Violation: Function 'bubble_sort' too long (12 > 10) (lines 4-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'bubble_sort' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'quick_sort' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'do_operations' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/1a_performance.py
- Violation: Function 'bubble_sort' too long (12 > 10) (lines 6-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'bubble_sort' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'quick_sort' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'partition' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort_iterative' too long (12 > 10) (lines 41-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort_iterative' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (14 > 10) (lines 55-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/2_pattern_matching.py
- Violation: Function 'bubble_sort' too long (12 > 10) (lines 4-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'bubble_sort' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort' too long (11 > 10) (lines 18-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'do_operations' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/3_immutability.py
- Violation: Function 'bubble_sort' too long (13 > 10) (lines 4-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'bubble_sort' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort' too long (11 > 10) (lines 19-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/4_pure.py
- Violation: Function 'bubble_sort' too long (12 > 10) (lines 4-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'bubble_sort' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort' too long (11 > 10) (lines 18-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/5_higher_order.py
- Violation: Function 'bubble_sort' too long (12 > 10) (lines 6-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'bubble_sort' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort' too long (11 > 10) (lines 20-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/6_composition.py
- Violation: Nested function 'apply' detected (line 18)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'bubble_sort' too long (12 > 10) (lines 24-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'bubble_sort' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort' too long (11 > 10) (lines 38-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/7_lazy_eval.py
- Violation: Nested function 'apply' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (13 > 10) (lines 26-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func/tests/test_smoke.py
- Violation: Missing type hints on return type in 'load_module' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_module' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'test_bubble_sort_preserves_input_immutability' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'test_lazy_composition_yields_incrementally' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func_design/function_arguments.py
- Violation: Missing one-line docstring for 'log_message' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func_design/function_naming.py
- Violation: Missing type hints on return type in 'public_function' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_private_function' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/func_design/generic_function.py
- Violation: Missing one-line docstring for 'merge_sort' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'merge' too long (18 > 10) (lines 23-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'merge' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (23 > 10) (lines 61-83)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func_design/higher_level_types.py
- Violation: Function 'main' too long (19 > 10) (lines 26-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func_design/options_function.py
- Violation: Function 'is_eligible' too long (13 > 10) (lines 19-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'is_eligible' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_eligible_v2' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/func_design/tests/test_smoke.py
- Violation: Missing type hints on params: capsys in 'test_log_message_formats_timestamp' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_log_message_formats_timestamp' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_api_request_merges_default_headers' too long (27 > 10) (lines 49-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: monkeypatch in 'test_api_request_merges_default_headers' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_api_request_merges_default_headers' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'fake_request' detected (line 52)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'fake_request' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'fake_request' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/1_oo/chat.py
- Violation: Function 'chatter' too long (16 > 10) (lines 13-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chatter' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'send_chat_request' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'send_chat_request' too long (11 > 10) (lines 16-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_chat_request' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/1_oo/json_helper.py
- Violation: Function 'parse_json' too long (14 > 10) (lines 6-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'parse_json' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/1_oo/main.py
- Violation: Function 'main' too long (16 > 10) (lines 9-24)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/1_oo/puzzle.py
- Violation: Missing type hints on return type in 'generate' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'generate' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '_filter_words' too long (12 > 10) (lines 41-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '_filter_words' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'print' too long (31 > 10) (lines 58-88)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'print' (line 58)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/2_functional/chat.py
- Violation: Function 'chatter' too long (16 > 10) (lines 13-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chatter' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'send_chat_request' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'send_chat_request' too long (11 > 10) (lines 16-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_chat_request' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/2_functional/json_helper.py
- Violation: Function 'parse_json' too long (14 > 10) (lines 6-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'parse_json' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/2_functional/main.py
- Violation: Function 'main' too long (13 > 10) (lines 9-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/2_functional/puzzle.py
- Violation: Function 'filter_words' too long (12 > 10) (lines 21-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'filter_words' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'generate_puzzle' too long (15 > 10) (lines 35-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_puzzle' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'print_puzzle' too long (30 > 10) (lines 52-81)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'print_puzzle' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/3_functional/chat.py
- Violation: Function 'chatter' too long (16 > 10) (lines 13-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chatter' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'send_chat_request' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'send_chat_request' too long (11 > 10) (lines 16-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_chat_request' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/3_functional/json_helper.py
- Violation: Function 'parse_json' too long (14 > 10) (lines 6-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'parse_json' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/3_functional/main.py
- Violation: Function 'main' too long (13 > 10) (lines 9-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/3_functional/puzzle.py
- Violation: Function 'filter_words' too long (12 > 10) (lines 24-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'filter_words' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'apply' detected (line 42)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'generate_puzzle' too long (15 > 10) (lines 48-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_puzzle' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'print_puzzle' too long (30 > 10) (lines 65-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'print_puzzle' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/4_functional/chat.py
- Violation: Function 'chatter' too long (16 > 10) (lines 13-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chatter' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'send_chat_request' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'send_chat_request' too long (11 > 10) (lines 16-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_chat_request' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/4_functional/json_helper.py
- Violation: Function 'parse_json' too long (14 > 10) (lines 6-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'parse_json' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/4_functional/main.py
- Violation: Function 'main' too long (13 > 10) (lines 9-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/funky/4_functional/puzzle.py
- Violation: Function 'filter_words' too long (12 > 10) (lines 25-36)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'filter_words' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'apply' detected (line 43)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'generate_puzzle' too long (23 > 10) (lines 49-71)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_puzzle' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'generate_str' detected (line 52)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Nested function 'generate_json_list' detected (line 56)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'print_puzzle' too long (30 > 10) (lines 74-103)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'print_puzzle' (line 74)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/gil/main.py
- Violation: Missing one-line docstring for 'is_prime' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_primes' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'threaded_count_primes' too long (19 > 10) (lines 30-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'threaded_count_primes' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'worker' detected (line 34)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'multiprocess_count_primes' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (31 > 10) (lines 62-92)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/gil/main_concurrent.py
- Violation: Missing type hints on return type in 'count_up' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/gil/main_multiproccessing.py
- Violation: Missing type hints on return type in 'count_up' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (11 > 10) (lines 10-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/gil/main_threading.py
- Violation: Missing type hints on return type in 'count_up' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (11 > 10) (lines 10-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/after/game.py
- Violation: Missing one-line docstring for 'update' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for '_apply_rules_to_cell' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/after/grid.py
- Violation: Missing one-line docstring for '__init__' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/after/main.py
- Violation: Function 'main' too long (14 > 10) (lines 16-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/after/tests/test_game.py
- Violation: Missing one-line docstring for 'test_grid_1' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'test_grid_2' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'test_grid_3' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/after/tests/test_grid.py
- Violation: Missing one-line docstring for 'test_is_cell_in_bounds' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/after/visualizers/console.py
- Violation: Missing one-line docstring for 'visualize_console' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/after/visualizers/plot.py
- Violation: Function 'visualize_plot' too long (14 > 10) (lines 15-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'visualize_plot' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/before/game_of_life.py
- Violation: Missing type hints on params: cell, live_neighbors, return type in 'apply' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cell, live_neighbors, return type in 'apply' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cell, live_neighbors, return type in 'apply' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cell, live_neighbors, return type in 'apply' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: rows, cols, return type in '__init__' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: row, col, return type in 'is_cell_in_bounds' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: row, col, return type in 'is_alive' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: row, col, return type in 'alive_neighbors' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__str__' (line 53)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: rows, cols, rules, return type in '__init__' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update' too long (17 > 10) (lines 63-79)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 63)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (28 > 10) (lines 82-109)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 82)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 82)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/before/test.py
- Violation: Missing type hints on return type in 'test_birth_rule_with_dead_cell_and_three_live_neighbors' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_birth_rule_with_dead_cell_and_two_live_neighbors' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_birth_rule_with_alive_cell' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_birth_rule_with_dead_cell_and_four_live_neighbors' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_lonely_death_rule_with_alive_cell_and_one_live_neighbor' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_lonely_death_rule_with_alive_cell_and_one_live_neighbor' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_lonely_death_rule_with_alive_cell_and_zero_live_neighbors' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_lonely_death_rule_with_alive_cell_and_zero_live_neighbors' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_lonely_death_rule_with_alive_cell_and_two_live_neighbors' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_lonely_death_rule_with_dead_cell' (line 54)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_stay_alive_rule_with_alive_cell_and_two_live_neighbors' (line 62)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_stay_alive_rule_with_alive_cell_and_two_live_neighbors' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_stay_alive_rule_with_alive_cell_and_three_live_neighbors' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_stay_alive_rule_with_alive_cell_and_three_live_neighbors' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_stay_alive_rule_with_alive_cell_and_one_live_neighbor' (line 76)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_stay_alive_rule_with_alive_cell_and_four_live_neighbors' (line 82)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_stay_alive_rule_with_dead_cell' (line 88)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_over_populate_rule_with_alive_cell_and_four_live_neighbors' (line 96)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_over_populate_rule_with_alive_cell_and_four_live_neighbors' (line 96)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_over_populate_rule_with_alive_cell_and_five_live_neighbors' (line 103)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_over_populate_rule_with_alive_cell_and_five_live_neighbors' (line 103)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_over_populate_rule_with_alive_cell_and_three_live_neighbors' (line 110)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_over_populate_rule_with_dead_cell' (line 116)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setUp' (line 124)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_initialization' (line 127)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_is_cell_in_bounds' (line 131)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_is_cell_in_bounds' (line 131)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_is_alive_with_dead_cell' (line 139)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_is_alive_with_alive_cell' (line 142)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_is_alive_with_out_of_bounds_cell' (line 146)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_is_alive_with_out_of_bounds_cell' (line 146)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_alive_neighbors_for_center_cell' (line 153)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_alive_neighbors_for_center_cell' (line 153)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_alive_neighbors_for_corner_cell' (line 163)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_alive_neighbors_for_corner_cell' (line 163)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'setUp' (line 174)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_grid_1' (line 177)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_grid_1' (line 177)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_grid_2' (line 186)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_grid_2' (line 186)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_grid_3' (line 195)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_grid_3' (line 195)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/golroast/before/visualizer.py
- Violation: Function 'visualize' too long (14 > 10) (lines 5-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: game, generations, sleep_time, return type in 'visualize' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'visualize' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/grpc_rest/grpc/analytics-service/analytics/analytics_pb2_grpc.py
- Violation: Function '__init__' too long (12 > 10) (lines 34-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: channel, return type in '__init__' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in '__init__' (line 34)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on params: request, context, return type in 'LogView' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'add_AnalyticsServiceServicer_to_server' too long (13 > 10) (lines 58-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: servicer, server, return type in 'add_AnalyticsServiceServicer_to_server' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_AnalyticsServiceServicer_to_server' (line 58)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'LogView' too long (28 > 10) (lines 78-105)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: request, target, options, channel_credentials, call_credentials, insecure, compression, wait_for_ready, timeout, metadata, return type in 'LogView' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'LogView' (line 78)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/grpc_rest/grpc/analytics-service/main.py
- Violation: Missing type hints on return type in 'initialize_database' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'LogView' too long (23 > 10) (lines 40-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: request, context, return type in 'LogView' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'LogView' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'serve' too long (11 > 10) (lines 65-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'serve' (line 65)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'serve' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/grpc_rest/rest/analytics-service/main.py
- Violation: Missing type hints on return type in 'initialize_database' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_db' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_db' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'startup_event' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'log_view' too long (19 > 10) (lines 67-85)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'log_view' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'log_view' (line 67)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/protocol/abc_concrete_example.py
- Violation: Missing type hints on params: filename, return type in '__init__' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'serialize' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'deserialize' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'write' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'read' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'serialize' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'deserialize' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'serialize' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'deserialize' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (12 > 10) (lines 44-55)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/protocol/abc_example.py
- Violation: Missing type hints on params: filename, return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'write' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/protocol/protocol_as_abc.py
- Violation: Missing type hints on return type in '__str__' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/protocol/protocol_as_abc_issues.py
- Violation: Missing type hints on params: filename, return type in '__init__' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'serialize' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'deserialize' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'write' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'read' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'serialize' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'deserialize' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'serialize' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: data, return type in 'deserialize' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (12 > 10) (lines 65-76)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 65)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/protocol/protocol_as_abc_mistyping.py
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/protocol/protocol_example.py
- Violation: Missing type hints on return type in '__str__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/pydantic_refresh/example.py
- Violation: Missing one-line docstring for 'validate' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/pydantic_refresh/example_2.py
- Violation: Missing type hints on params: cls in 'validate_name' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'validate_name' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: cls in 'validate_role' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'validate_role' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'validate_user' too long (11 > 10) (lines 61-71)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: cls in 'validate_user' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'validate_user' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'validate' (line 74)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (39 > 10) (lines 83-121)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 83)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/pydantic_refresh/example_3.py
- Violation: Missing type hints on params: cls in 'validate_name' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'validate_name' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: cls in 'validate_role' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'validate_role' (line 56)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'validate_user_pre' too long (11 > 10) (lines 68-78)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: cls in 'validate_user_pre' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'validate_user_pre' (line 68)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: cls, v in 'serialize_role' (line 88)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: serializer, info in 'serialize_user' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (28 > 10) (lines 98-125)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 98)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/pydantic_refresh/example_4.py
- Violation: Missing type hints on return type in 'create_user' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (46 > 10) (lines 54-99)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/01_sqlalchemy.py
- Violation: Missing type hints on return type in '__repr__' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (15 > 10) (lines 21-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/02_beautifulsoup.py
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/02_scrape_check.py
- Violation: Missing one-line docstring for 'can_scrape' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/03_sympy.py
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/05_pickle.py
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/06_pygame.py
- Violation: Function 'main' too long (23 > 10) (lines 5-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/07_missingno.py
- Violation: Function 'main' too long (25 > 10) (lines 8-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/08_jinja2.py
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/python15/09_watchdog.py
- Violation: Missing type hints on params: event, return type in 'on_modified' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (20 > 10) (lines 13-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/10_returns.py
- Violation: Missing type hints on return type in 'divide' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/11_numerizer.py
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/python15/12_box.py
- Violation: Function 'main' too long (11 > 10) (lines 5-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python15/13_pipe.py
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/python15/14_nicegui.py
- Violation: Function 'home' too long (11 > 10) (lines 6-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'home' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'home' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'increment' detected (line 12)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'increment' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/python_3_13/additional_info_classes.py
- Violation: Missing type hints on return type in '__init__' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'give_raise' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (12 > 10) (lines 33-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_3_13/advantage_jit.py
- Violation: Function 'create_image' too long (18 > 10) (lines 9-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_image' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'write_image_to_file' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_3_13/circular_reference.py
- Violation: Function 'main' too long (16 > 10) (lines 12-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_3_13/deprecator_decorator.py
- Violation: Function 'levenshtein_distance' too long (21 > 10) (lines 12-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'levenshtein_distance' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_3_13/disadvantage_jit.py
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_3_13/garbage_collection.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (16 > 10) (lines 33-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_3_13/garbage_collection_time.py
- Violation: Function 'create_large_cycle' too long (11 > 10) (lines 10-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'create_large_cycle' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_large_cycle' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'measure_gc_efficiency' too long (15 > 10) (lines 23-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'measure_gc_efficiency' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (13 > 10) (lines 40-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_3_13/gil_test.py
- Violation: Missing one-line docstring for 'is_prime' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_primes' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'threaded_count_primes' too long (19 > 10) (lines 30-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'threaded_count_primes' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'worker' detected (line 34)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'multiprocess_count_primes' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (31 > 10) (lines 62-92)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_3_13/new_stuff.py
- Violation: Function 'main' too long (21 > 10) (lines 18-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_cli/notes/bulk_crud.py
- Violation: Function 'create' too long (19 > 10) (lines 19-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'create' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'delete' too long (14 > 10) (lines 43-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'delete' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update' too long (16 > 10) (lines 63-78)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 63)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'to_snake_case' (line 81)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'to_kebab_case' (line 87)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'to_camel_case' (line 93)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'to_pascal_case' (line 98)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'rename' too long (18 > 10) (lines 118-135)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'rename' (line 118)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/python_cli/notes/config.py
- Violation: Missing type hints on return type in 'load_config' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'save_config' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/python_cli/notes/crud.py
- Violation: Function 'create' too long (16 > 10) (lines 14-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'create' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'read' too long (14 > 10) (lines 35-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'read' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update' too long (15 > 10) (lines 55-69)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 55)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'delete' (line 75)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'show' too long (18 > 10) (lines 91-108)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'show' (line 91)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/python_cli/notes/file.py
- Violation: Function 'create_files' too long (22 > 10) (lines 7-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_files' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'load' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'save' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'save' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'exists' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'exists' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/python_cli/notes/notes.py
- Violation: Missing type hints on return type in 'cli' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bulk' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'config' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'show' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/rate_limiting/fastapi_rate_limiter.py
- Violation: Missing one-line docstring for 'main' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/rate_limiting/rate_limiter.py
- Violation: Function 'rate_limit' too long (47 > 10) (lines 30-76)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'rate_limit' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 31)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'decorator' too long (44 > 10) (lines 31-74)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'decorator' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 35)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'wrapper' too long (38 > 10) (lines 35-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'wrapper' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/rate_limiting/rate_limiter_ip_only.py
- Violation: Function 'rate_limit' too long (35 > 10) (lines 15-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'rate_limit' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'decorator' too long (32 > 10) (lines 16-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'decorator' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'wrapper' too long (26 > 10) (lines 20-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'wrapper' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/repository/after.py
- Violation: Missing one-line docstring for 'get' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'add' too long (15 > 10) (lines 47-61)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'add' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (15 > 10) (lines 63-77)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 84)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/repository/before.py
- Violation: Missing type hints on return type in 'connect' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cls in 'create_table' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cls in 'get_post' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_post' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: cls in 'get_all_posts' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cls, title, content in 'add_post' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cls in 'update_post' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_post' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: cls in 'delete_post' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/repository/mock_tests.py
- Violation: Missing type hints on return type in 'test_add' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_get_all' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_update' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_delete' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_delete' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/repository/post_repo.py
- Violation: Missing one-line docstring for 'get' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'add' too long (15 > 10) (lines 33-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'add' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (15 > 10) (lines 49-63)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__repr__' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/repository/with_mock.py
- Violation: Missing type hints on return type in '__init__' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/returns/basic_division.py
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/returns/exception_map_1.py
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/returns/exception_map_2.py
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/returns/io_container.py
- Violation: Missing one-line docstring for 'main' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/returns/io_container_result.py
- Violation: Missing one-line docstring for 'read_file' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/returns/maybe.py
- Violation: Missing type hints on params: user_id in 'find_user' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/returns/maybe_spr.py
- Violation: Missing type hints on params: user_id in 'find_user' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: user_id, return type in 'handle_user_data' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'handle_user_data' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/returns/railway.py
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/rust_bindings/main_step1.py
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/rust_bindings/main_step2.py
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/rust_bindings/main_step3.py
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/sqlalchemy/oop_approach.py
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/sqlalchemy/relationship.py
- Violation: Missing type hints on return type in '__init__' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (25 > 10) (lines 79-103)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 79)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/sqlmodel/advanced_example_relationships.py
- Violation: Missing type hints on return type in 'get_session' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_team' (line 63)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_hero' (line 72)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'assign_hero_to_team' (line 81)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'assign_hero_to_team' (line 81)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'create_mission' (line 94)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'assign_hero_to_mission' (line 103)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'assign_hero_to_mission' (line 103)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'read_hero' (line 116)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'read_team' (line 125)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'read_mission' (line 134)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/sqlmodel/basic_example_sqlalchemy.py
- Violation: Missing type hints on return type in 'get_session' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_session' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'create_hero' (line 53)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_hero' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'read_heroes' (line 63)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'read_hero' (line 70)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update_hero' too long (12 > 10) (lines 79-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update_hero' (line 79)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_hero' (line 79)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'delete_hero' (line 95)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'delete_hero' (line 95)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/sqlmodel/basic_example_sqlmodel.py
- Violation: Missing type hints on return type in 'get_session' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_hero' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'read_heroes' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'read_hero' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update_hero' too long (11 > 10) (lines 58-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update_hero' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_hero' (line 58)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'delete_hero' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'delete_hero' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/streamlit/hello_world.py
- Violation: Function 'configure_available_algo_heuristics' too long (13 > 10) (lines 16-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'configure_available_algo_heuristics' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/streamlit/sidebar.py
- Violation: Function 'configure_available_algo_heuristics' too long (13 > 10) (lines 22-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'configure_available_algo_heuristics' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'configure_sidebar' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_plot' too long (11 > 10) (lines 46-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_plot' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 59)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/streamlit/sidebar_expanded.py
- Violation: Function 'configure_available_algo_heuristics' too long (13 > 10) (lines 22-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'configure_available_algo_heuristics' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'configure_sidebar' too long (26 > 10) (lines 37-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'configure_sidebar' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_plot' too long (11 > 10) (lines 65-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_plot' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 78)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/streamlit/simple_plot.py
- Violation: Function 'configure_available_algo_heuristics' too long (13 > 10) (lines 22-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'configure_available_algo_heuristics' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_plot' too long (11 > 10) (lines 37-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_plot' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/streamlit/utils.py
- Violation: Function 'generate_maze' too long (15 > 10) (lines 26-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_maze' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/custom_exceptions/basic_example.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'age' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'age' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/custom_exceptions/custom_exceptions.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'load_item' too long (11 > 10) (lines 26-36)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'load_item' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_item' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/custom_exceptions/else_clause_use_case.py
- Violation: Function 'main' too long (13 > 10) (lines 8-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/custom_exceptions/exception_chaining.py
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/custom_exceptions/exception_with_custom_data.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/custom_exceptions/how_to_use_exceptions.py
- Violation: Missing one-line docstring for 'rent_car' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/dependency_injection/after/main.py
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/dependency_injection/after/services.py
- Violation: Missing one-line docstring for 'send_email' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/dependency_injection/after/test_email_sender.py
- Violation: Missing type hints on return type in 'test_email_sender_with_smtp' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_email_sender_with_smtp' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_email_sender_with_sendgrid' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_email_sender_with_sendgrid' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_email_sender_with_mailchimp' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_email_sender_with_mailchimp' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_email_sender_with_mailchimp_attachment' too long (11 > 10) (lines 36-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_email_sender_with_mailchimp_attachment' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_email_sender_with_mailchimp_attachment' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_email_sender_with_default' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_email_sender_with_default' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/dependency_injection/before/email_sender.py
- Violation: Function 'send_email' too long (21 > 10) (lines 13-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_email' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/dependency_injection/before/main.py
- Violation: Function 'main' too long (13 > 10) (lines 5-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/dependency_injection/before/services.py
- Violation: Missing one-line docstring for 'send_email' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/dependency_injection/before/test_email_sender.py
- Violation: Function 'test_send_email_mailchimp' too long (12 > 10) (lines 5-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_send_email_mailchimp' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_send_email_mailchimp' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_send_email_sendgrid' too long (13 > 10) (lines 19-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_send_email_sendgrid' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_send_email_sendgrid' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_send_email_smtp' too long (13 > 10) (lines 34-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_send_email_smtp' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_send_email_smtp' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fail_fast/employee_portal/after_main.py
- Violation: Function 'create_employee' too long (14 > 10) (lines 25-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'create_employee' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_employee' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'read_employees' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'read_employee' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update_employee' too long (18 > 10) (lines 55-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update_employee' (line 55)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_employee' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'delete_employee' (line 76)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'delete_employee' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'pay_salary' too long (20 > 10) (lines 86-105)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'pay_salary' (line 86)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pay_salary' (line 86)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fail_fast/employee_portal/database/database.py
- Violation: Missing type hints on return type in 'close_connection' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/tuesday_tips/fail_fast/employee_portal/employees.py
- Violation: Function 'create' too long (19 > 10) (lines 10-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'create' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'index' too long (14 > 10) (lines 31-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'index' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'show' too long (14 > 10) (lines 47-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'show' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (25 > 10) (lines 63-87)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'delete' too long (15 > 10) (lines 90-104)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'delete' (line 90)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fail_fast/employee_portal/main.py
- Violation: Missing type hints on return type in 'create_employee' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_employee' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'read_employees' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'read_employee' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update_employee' too long (13 > 10) (lines 50-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update_employee' (line 50)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_employee' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'delete_employee' (line 66)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'delete_employee' (line 66)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'pay_salary' too long (27 > 10) (lines 76-102)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'pay_salary' (line 76)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pay_salary' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fail_fast/employee_portal/payment.py
- Violation: Missing type hints on return type in '__init__' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/tuesday_tips/fail_fast/tests/test_main.py
- Violation: Missing type hints on return type in 'test_successful_employee_update' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_successful_employee_update' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_update_non_existing_employee' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_update_non_existing_employee' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_invalid_update_missing_fields' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/alembic/env.py
- Violation: Function 'run_migrations_offline' too long (22 > 10) (lines 36-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'run_migrations_offline' (line 36)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'run_async_migrations' too long (16 > 10) (lines 67-82)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'run_async_migrations' (line 67)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/alembic/versions/1d6ef8d6c1cf_add_city_and_weather_tables.py
- Violation: Function 'upgrade' too long (28 > 10) (lines 24-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'upgrade' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'downgrade' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/app/api/routes/cities.py
- Violation: Missing one-line docstring for 'create_city' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_cities' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_city' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/app/api/routes/weathers.py
- Violation: Missing one-line docstring for 'create_weather' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_weathers' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_weather' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/app/crud/cities.py
- Violation: Missing one-line docstring for 'create_city' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_city' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/app/crud/weathers.py
- Violation: Missing one-line docstring for 'get_weather' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_weather' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_weather' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/app/database/session.py
- Violation: Missing type hints on return type in '__init__' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'close' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'close' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'connect' too long (11 > 10) (lines 33-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'connect' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'session' too long (14 > 10) (lines 46-59)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'session' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_db_session' (line 65)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/app/database/tables.py
- Violation: Missing type hints on return type in 'create_tables' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/app/exceptions/exceptions.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/app/main.py
- Violation: Missing type hints on return type in 'lifespan' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'lifespan' (line 22)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'create_exception_handler' too long (16 > 10) (lines 36-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_exception_handler' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'exception_handler' detected (line 41)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'exception_handler' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/fastapi_custom_exceptions/skypulse/app/models/__init__.py
- Violation: Import not at top of file (line 8)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 9)
  - Minimal fix: Move imports above executable statements (keep module imports together).
### 2024/tuesday_tips/generics/main.py
- Violation: Function 'main' too long (12 > 10) (lines 6-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/generics/numeric_stack.py
- Violation: Missing one-line docstring for 'average' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/invariant/class_invariance.py
- Violation: Missing type hints on return type in '__init__' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'place_piece' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'can_place_bishop' too long (15 > 10) (lines 43-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'can_place_bishop' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for '__str__' (line 59)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/invariant/loop_invariant.py
- Violation: Missing one-line docstring for 'find_max' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/jinja2/chat.py
- Violation: Function 'chatter' too long (16 > 10) (lines 13-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chatter' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'send_chat_request' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'send_chat_request' too long (11 > 10) (lines 16-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_chat_request' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/jinja2/jinja_helper.py
- Violation: Missing one-line docstring for 'process_template' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/jinja2/main.py
- Violation: Function 'main' too long (28 > 10) (lines 11-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/async_main.py
- Violation: Missing one-line docstring for 'main' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/client.py
- Violation: Missing one-line docstring for 'initialize_openai_client' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'initialize__async_openai_client' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/file_handler.py
- Violation: Missing one-line docstring for 'read_file' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/main.py
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/tip_1/chunker.py
- Violation: Function 'concatenate_sentences' too long (14 > 10) (lines 12-25)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'concatenate_sentences' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/tip_1/encoding.py
- Violation: Missing one-line docstring for 'get_number_of_tokens' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/tip_1/request_handler.py
- Violation: Missing one-line docstring for 'send_request' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'handle_request' too long (19 > 10) (lines 23-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'handle_request' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/tip_2/rate_limiter.py
- Violation: Function 'rate_limit' too long (21 > 10) (lines 7-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'rate_limit' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 8)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'decorator' too long (18 > 10) (lines 8-25)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'decorator' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 12)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'wrapper' too long (12 > 10) (lines 12-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'wrapper' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/tip_2/request_handler.py
- Violation: Missing one-line docstring for 'send_request' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'handle_request' too long (19 > 10) (lines 23-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'handle_request' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/tip_3/request_handler.py
- Violation: Missing one-line docstring for 'send_request_async' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'handle_request' too long (12 > 10) (lines 27-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'handle_request' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/openai/tip_3/timer.py
- Violation: Function 'timer' too long (23 > 10) (lines 12-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'timer' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'wrapper' too long (17 > 10) (lines 16-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'wrapper' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'wrapper' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/regex/benchmark/timer.py
- Violation: Function 'timer_decorator' too long (11 > 10) (lines 6-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'timer_decorator' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 7)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/regex/dashboard/src/components/layout.py
- Violation: Function 'create_layout' too long (26 > 10) (lines 12-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_layout' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/regex/dashboard/src/components/line_chart.py
- Violation: Missing one-line docstring for 'render' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/regex/dashboard/src/data/reader.py
- Violation: Function 'load_json' too long (25 > 10) (lines 5-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'load_json' (line 5)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2024/tuesday_tips/storing_credentials/main.py
- Violation: Function 'main' too long (20 > 10) (lines 12-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/testing_async/fetch_event.py
- Violation: Missing one-line docstring for 'read_data' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'fetch_event' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/testing_async/main.py
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/testing_async/test/fixture_based_fetch_event_test.py
- Violation: Missing type hints on return type in 'session' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'event_loop' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_fetch_event' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_fetch_multiple_events_with_custom_event_loop' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_fetch_multiple_events_with_custom_event_loop' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/tuesday_tips/testing_async/test/plugin_based_fetch_event_test.py
- Violation: Missing type hints on return type in 'session' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_fetch_event' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_fetch_event' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_fetch_multiple_events' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_fetch_multiple_events' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/uncommon_db/chat.py
- Violation: Function 'chatter' too long (22 > 10) (lines 15-36)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chatter' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'send_chat_request' detected (line 25)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'send_chat_request' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/uncommon_db/llm_example.py
- Violation: Function 'store_data' too long (12 > 10) (lines 26-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'store_data' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'retrieve_data' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/uncommon_db/milvus_example.py
- Violation: Function 'main' too long (32 > 10) (lines 5-36)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/uncommon_db/neo4j_example.py
- Violation: Missing one-line docstring for 'add_friend' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/uncommon_db/redis_example.py
- Violation: Missing one-line docstring for '_decode' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'real_time_data' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'task_queue' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'redis_set' (line 58)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'pub_sub_messaging' too long (30 > 10) (lines 77-106)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'pub_sub_messaging' (line 77)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'message_handler' detected (line 80)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Nested function 'listen_for_messages' detected (line 84)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'listen_for_messages' (line 84)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (25 > 10) (lines 109-133)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 109)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/unit_of_work/unit_of_work.py
- Violation: Function 'create_user' too long (13 > 10) (lines 68-80)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_user' (line 68)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_user' too long (23 > 10) (lines 83-105)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_user' (line 83)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'unit' too long (11 > 10) (lines 130-140)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'unit' (line 130)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (20 > 10) (lines 143-162)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 143)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/unit_of_work/unit_of_work_basic.py
- Violation: Missing one-line docstring for 'insert_new' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_dirty' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_removed' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (18 > 10) (lines 54-71)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/unit_of_work/unit_of_work_repository.py
- Violation: Missing type hints on return type in '__init__' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__exit__' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_tables' too long (11 > 10) (lines 29-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_tables' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 50)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__enter__' (line 72)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__exit__' too long (12 > 10) (lines 79-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__exit__' (line 79)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (19 > 10) (lines 93-111)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 93)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/vscode_python/src/main.py
- Violation: Function 'levenshtein_distance' too long (21 > 10) (lines 4-24)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'levenshtein_distance' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/weird_things/10_return_after.py
- Violation: Missing type hints on return type in 'f' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/weird_things/12_function_attribute_mutation.py
- Violation: Missing type hints on return type in 'timer' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
### 2024/weird_things/13_class_members.py
- Violation: Function 'main' too long (12 > 10) (lines 8-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/weird_things/13_class_members_dataclass.py
- Violation: Function 'main' too long (12 > 10) (lines 10-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/weird_things/1_integer_caching.py
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/weird_things/2_default_empty_list.py
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/weird_things/3_not_implemented.py
- Violation: Function 'main' too long (18 > 10) (lines 24-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/weird_things/5_booleans_subclassing_integers.py
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/weird_things/6_reference_inconsistency.py
- Violation: Missing type hints on return type in 'f' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (15 > 10) (lines 8-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2024/weird_things/8_for_else_clause.py
- Violation: Missing one-line docstring for 'check_element_existence' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_abc/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/abstraction/abstraction_abc/filters/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/abstraction/abstraction_abc/filters/grayscale.py
- Violation: Missing one-line docstring for 'apply' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_abc/filters/invert.py
- Violation: Missing one-line docstring for 'apply' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_abc/main.py
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_abc/process_img.py
- Violation: Missing one-line docstring for 'process_img' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_callable/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/abstraction/abstraction_callable/filters/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/abstraction/abstraction_callable/filters/grayscale.py
- Violation: Missing one-line docstring for 'apply_grayscale' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_callable/filters/sepia.py
- Violation: Function 'apply_sepia' too long (15 > 10) (lines 5-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'apply_sepia' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_callable/main.py
- Violation: Missing one-line docstring for 'make_grayscale_filter' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'filter_func' detected (line 11)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'make_invert_filter' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'filter_func' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'filter_func' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_none/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/abstraction/abstraction_none/filters/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/abstraction/abstraction_none/filters/grayscale.py
- Violation: Missing one-line docstring for 'apply' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_none/main.py
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_none/process_img.py
- Violation: Function 'process_img' too long (13 > 10) (lines 9-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_img' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_protocol/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/abstraction/abstraction_protocol/filters/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/abstraction/abstraction_protocol/filters/grayscale.py
- Violation: Missing one-line docstring for 'apply' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_protocol/filters/invert.py
- Violation: Missing one-line docstring for 'apply' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_protocol/main.py
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/abstraction/abstraction_protocol/process_img.py
- Violation: Missing one-line docstring for 'process_img' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/aidesign/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/aidesign/chain_of_responsibility.py
- Violation: Missing one-line docstring for 'handle_flight' (line 122)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'handle_hotel' too long (11 > 10) (lines 130-140)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'handle_hotel' (line 130)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'handle_activities' (line 143)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'plan_trip' too long (13 > 10) (lines 154-166)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'plan_trip' (line 154)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'plan_trip' (line 154)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 174)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/aidesign/observer.py
- Violation: Missing one-line docstring for 'notify' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'notify' too long (14 > 10) (lines 47-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'notify' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_with_observers' too long (22 > 10) (lines 68-89)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run_with_observers' (line 68)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (13 > 10) (lines 110-122)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 110)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 110)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/aidesign/strategy.py
- Violation: Missing one-line docstring for 'professional_agent' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'fun_agent' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'budget_agent' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_travel_strategy' too long (13 > 10) (lines 80-92)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run_travel_strategy' (line 80)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run_travel_strategy' (line 80)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 100-110)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 100)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 100)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/anti/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/anti/abstraction.py
- Violation: Missing one-line docstring for 'to_json' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'to_json' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (16 > 10) (lines 80-95)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 80)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/anti/data_processing.py
- Violation: Function 'normalize_columns' too long (11 > 10) (lines 10-20)
  - Minimal fix: Split into focused helpers; use early returns.
### 2025/anti/decorator_inject_before.py
- Violation: Missing one-line docstring for 'inject_config' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 14)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'decorator' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2025/anti/exception_control_flow_after.py
- Violation: Missing one-line docstring for 'get_weather_forecast' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/anti/exception_control_flow_before.py
- Violation: Missing one-line docstring for 'get_weather_forecast' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/anti/hardcoded_after.py
- Violation: Function 'get_translations' too long (15 > 10) (lines 27-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_translations' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: nrows, return type in 'load_data' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/anti/inappropriate_intimacy.py
- Violation: Missing one-line docstring for 'to_json' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 56)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/anti/overengineering_after.py
- Violation: Missing one-line docstring for 'export_to_csv' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'export_to_json' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/anti/overengineering_before.py
- Violation: Missing one-line docstring for 'export' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'export' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_exporter' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 59)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/anti/overriding_new_after.py
- Violation: Missing one-line docstring for 'get_payment_method' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/anti/overriding_new_before.py
- Violation: Missing type hints on params: cls, return type in '__new__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__new__' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/anti/static_methods_after.py
- Violation: Function 'main' too long (14 > 10) (lines 7-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/anti/static_methods_before.py
- Violation: Function 'normalize_columns' too long (11 > 10) (lines 13-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (14 > 10) (lines 31-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/brittle/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/brittle/contradicting.py
- Violation: Function 'main' too long (12 > 10) (lines 30-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/brittle/returning_none.py
- Violation: Function 'get_users' too long (21 > 10) (lines 37-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_users' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (23 > 10) (lines 68-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 68)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/brittle/type_logic.py
- Violation: Function 'process_content' too long (29 > 10) (lines 10-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: content, return type in 'process_content' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_content' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (28 > 10) (lines 41-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/builder/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/builder/htmlbuilder.py
- Violation: Function 'render' too long (15 > 10) (lines 12-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/builder/main.py
- Violation: Function 'main' too long (21 > 10) (lines 6-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/builder/viewer.py
- Violation: Function '_serve' too long (12 > 10) (lines 18-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '_serve' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/context/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/context/before.py
- Violation: Missing one-line docstring for 'render_article' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (14 > 10) (lines 21-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/context/context_v1.py
- Violation: Missing one-line docstring for 'render_article' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (19 > 10) (lines 41-59)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/context/context_v2.py
- Violation: Missing one-line docstring for 'render_article' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'publish_article' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (17 > 10) (lines 68-84)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 68)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/context/db.py
- Violation: Missing one-line docstring for 'init_db' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'db_session' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/coupling-hard/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/coupling-hard/content_coupling_after.py
- Violation: Missing one-line docstring for 'withdraw' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/coupling-hard/content_coupling_before.py
- Violation: Missing one-line docstring for 'withdraw' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/coupling-hard/global_coupling_after.py
- Violation: Missing one-line docstring for '_make_request' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/coupling-hard/global_coupling_before.py
- Violation: Missing one-line docstring for 'make_request' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/coupling-hard/global_coupling_data_coupling.py
- Violation: Function 'make_request' too long (18 > 10) (lines 11-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'make_request' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/coupling-hard/global_coupling_problem.py
- Violation: Missing one-line docstring for '_make_request' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'send_invoice' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/coupling-hard/stamp_coupling_after.py
- Violation: Function 'main' too long (11 > 10) (lines 42-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/coupling-hard/stamp_coupling_before.py
- Violation: Function 'main' too long (11 > 10) (lines 35-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/dataclasses/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/dataclasses/fastapi_example.py
- Violation: Missing type hints on return type in 'create_book' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_book' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'list_books' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/dataclasses/fastapi_model_example.py
- Violation: Missing type hints on return type in 'create_book' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_book' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'list_books' (line 66)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/dataclasses/fastapi_model_example_v2.py
- Violation: Missing type hints on return type in 'create_book' (line 55)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_book' (line 62)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'list_books' (line 70)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/dataclasses/fastapi_sqlalchemy.py
- Violation: Missing type hints on return type in 'get_db' (line 63)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_db' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'create_book' (line 82)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_book' (line 82)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_book' (line 91)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'list_books' (line 99)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/dataclasses/pydantic_dc.py
- Violation: Missing type hints on params: cls, return type in 'pages_must_be_positive' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cls, return type in 'age_must_be_positive' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (14 > 10) (lines 29-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/decorators/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/decorators/dec_order.py
- Violation: Missing one-line docstring for 'authenticate' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 9)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/decorators/rate_limit.py
- Violation: Missing one-line docstring for 'main' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/duckdb/convex_data/pymetric/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/duckdb/data/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/duckdb/data/generate_data.py
- Violation: Function 'generate_employee_csv' too long (35 > 10) (lines 9-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_employee_csv' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/database/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/duckdb/database/in_memory.py
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/database/in_memory_gotcha.py
- Violation: Function 'main' too long (12 > 10) (lines 15-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/database/persistent.py
- Violation: Function 'main' too long (15 > 10) (lines 5-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/handle_csv/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/duckdb/handle_csv/with_duckdb.py
- Violation: Function 'main' too long (29 > 10) (lines 6-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/handle_csv/with_pandas.py
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/multihreaded/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/duckdb/multihreaded/using_multiprocessing.py
- Violation: Function 'load_data' too long (13 > 10) (lines 6-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (26 > 10) (lines 33-58)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/multihreaded/using_threading.py
- Violation: Function 'load_data' too long (13 > 10) (lines 6-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (24 > 10) (lines 33-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/querying/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/duckdb/querying/automatic_registration.py
- Violation: Function 'main' too long (17 > 10) (lines 5-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/querying/manual_registration.py
- Violation: Function 'main' too long (19 > 10) (lines 5-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/duckdb/sql_extensions.py
- Violation: Function 'main' too long (23 > 10) (lines 5-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/efficient-python-dockerfile/src/main.py
- Violation: Missing type hints on return type in 'hello' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/functions/1_lambda.py
- Violation: Nested function 'greet' detected (line 5)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on params: name, return type in 'greet' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/functions/3_decorator.py
- Violation: Function 'print_result' too long (13 > 10) (lines 6-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'print_result' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 9)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'decorator' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 11)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2025/functions/5_exec.py
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/functions/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/gitbranch/src/main.py
- Violation: Missing type hints on return type in 'hello_formal' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'hello' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'goodbye' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/gitbranch/tests/test_main.py
- Violation: Missing type hints on return type in 'test_hello' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_hello_name' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_goodbye' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_goodbye_name' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_hello_formal' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/go/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/go/api/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/go/api/python_api.py
- Violation: Function 'do_GET' too long (24 > 10) (lines 9-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'do_GET' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/go/api/python_fastapi.py
- Violation: Missing type hints on return type in 'hello' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/go/benchmark1/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/go/benchmark1/performance.py
- Violation: Missing type hints on params: n, return type in 'is_prime' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'is_prime' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: limit, return type in 'count_primes' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/go/benchmark2/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/go/error_handling.py
- Violation: Function 'read_and_sum_integers' too long (15 > 10) (lines 4-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: file_path, return type in 'read_and_sum_integers' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'read_and_sum_integers' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 21-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/libraries/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/libraries/fastapi_page_example.py
- Violation: Missing type hints on return type in 'get_items' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/libraries/flet_example.py
- Violation: Missing type hints on return type in 'main' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/libraries/textual_example.py
- Violation: Missing type hints on return type in 'compose' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/map/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/map/basic_example.py
- Violation: Function 'main' too long (14 > 10) (lines 10-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/basic_example_comp.py
- Violation: Function 'main' too long (12 > 10) (lines 10-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/basic_example_map.py
- Violation: Function 'main' too long (11 > 10) (lines 10-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/benchmark.py
- Violation: Function 'main' too long (27 > 10) (lines 12-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/complex_logic.py
- Violation: Function 'transform' too long (12 > 10) (lines 5-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'transform' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/complex_logic_comp.py
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/complex_logic_map.py
- Violation: Missing one-line docstring for 'transform' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/early_exit.py
- Violation: Missing one-line docstring for 'main' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/early_exit_filter.py
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/exception_handling.py
- Violation: Missing one-line docstring for 'parse_numbers' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/exception_handling_map.py
- Violation: Missing one-line docstring for 'parse_numbers' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'safe_convert' detected (line 5)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'safe_convert' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/side_effects.py
- Violation: Missing one-line docstring for 'write_warnings' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/map/side_effects_map.py
- Violation: Missing one-line docstring for 'write_warnings' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'process' detected (line 5)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'process' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/mcp-server/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/mcp-server/mcp_videos.py
- Violation: Function 'format_video' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'get_videos' too long (13 > 10) (lines 25-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_videos' (line 25)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2025/mcp-server/mcp_videos_api.py
- Violation: Function 'format_video' too long (11 > 10) (lines 13-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'get_videos' too long (22 > 10) (lines 27-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_videos' (line 27)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2025/mcp-server/video_api.py
- Violation: Function 'get_videos' too long (21 > 10) (lines 23-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'get_videos' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/project/app/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/project/app/api/v1/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/project/app/api/v1/user.py
- Violation: Missing type hints on return type in 'get_users' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_user' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_user' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update_user' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'delete_user' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/project/app/core/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/project/app/core/config.py
- Violation: Missing type hints on return type in 'db_url' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/project/app/core/logging.py
- Violation: Missing type hints on return type in 'setup_logging' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/project/app/db/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/project/app/models/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/project/app/services/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/project/app/services/user_service.py
- Violation: Missing type hints on return type in '__init__' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_user' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_user' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_user' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/project/tests/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/project/tests/api/v1/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/project/tests/api/v1/test_user.py
- Violation: Missing type hints on return type in 'override_get_user_service' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'test_create_and_get_user' too long (14 > 10) (lines 22-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_create_and_get_user' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_create_and_get_user' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/pydanticai/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/pydanticai/main.py
- Violation: Function 'main' too long (26 > 10) (lines 74-99)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 74)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/python314/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/python314/annot.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/python314/compress.py
- Violation: Function 'benchmark_compression' too long (21 > 10) (lines 12-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (25 > 10) (lines 35-59)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/python314/exception_parenthesis.py
- Violation: Parse error
  - Minimal fix: Fix syntax so file parses: multiple exception types must be parenthesized (<unknown>, line 16)
### 2025/python314/template_strings.py
- Violation: Parse error
  - Minimal fix: Fix syntax so file parses: invalid syntax (<unknown>, line 41)
### 2025/registry/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/registry/basic_example.py
- Violation: Missing type hints on return type in 'register_exporter' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'register_exporter' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 13)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'decorator' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'decorator' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 15)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'main' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/registry/main.py
- Violation: Missing one-line docstring for 'register_with_typer' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/registry/registry.py
- Violation: Missing type hints on return type in 'register_command' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'register_command' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 9)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'decorator' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/sdk/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/sdk/sdk_v0_example.py
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/sdk/sdk_v1/client.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/sdk/sdk_v1/user.py
- Violation: Missing type hints on params: cls in 'find' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/sdk/sdk_v1_example.py
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/sdk/sdk_v2/client.py
- Violation: Missing type hints on return type in 'set_credentials' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'request' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/sdk/sdk_v2/user.py
- Violation: Missing type hints on params: cls in 'find' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/sdk/sdk_v2_example.py
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/sdk/sdk_v3/base.py
- Violation: Missing one-line docstring for 'save' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'load' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/sdk/sdk_v3/client.py
- Violation: Missing type hints on return type in 'set_credentials' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'request' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/sdk/sdk_v3_example.py
- Violation: Function 'main' too long (15 > 10) (lines 6-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/sdk/test_api.py
- Violation: Function 'get_api_key' too long (12 > 10) (lines 18-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'get_api_key' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_api_key' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'create_user' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_users' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_user' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update_user' (line 65)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_user' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'delete_user' (line 74)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 81)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/serverless/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/serverless/function/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/serverless/function/main.py
- Violation: Missing type hints on return type in 'name' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'channels_handler' too long (11 > 10) (lines 29-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'channels_handler' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/__main__.py
- Violation: Function 'cli' too long (33 > 10) (lines 16-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'cli' (line 16)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2025/simple-pytest/src/audio/chunking.py
- Violation: Function 'chunk_audio' too long (36 > 10) (lines 11-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'chunk_audio' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/audio/grouping.py
- Violation: Function 'combine' too long (16 > 10) (lines 7-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'combine' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'group_audio_segments' too long (42 > 10) (lines 25-66)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'group_audio_segments' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/client.py
- Violation: Function 'initiate_client' too long (11 > 10) (lines 8-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'initiate_client' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'initate_async_client' too long (11 > 10) (lines 21-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'initate_async_client' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'check_validity' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/commands.py
- Violation: Function 'transcribe' too long (31 > 10) (lines 50-80)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'transcribe' (line 50)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'translate' too long (56 > 10) (lines 99-154)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'create' too long (12 > 10) (lines 170-181)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'update' too long (23 > 10) (lines 260-282)
  - Minimal fix: Split into focused helpers; use early returns.
### 2025/simple-pytest/src/config.py
- Violation: Function 'create_config_file' too long (11 > 10) (lines 65-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_config_file' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'find_section' too long (11 > 10) (lines 84-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'find_section' (line 84)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'reset_config_file' (line 97)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'set_config' too long (13 > 10) (lines 107-119)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'set_config' (line 107)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'set_config_value' too long (12 > 10) (lines 122-133)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'set_config_value' (line 122)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_config' (line 136)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'read_config' too long (23 > 10) (lines 147-169)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'read_config' (line 147)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'read_config' (line 147)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_dict' (line 172)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/file.py
- Violation: Missing type hints on return type in 'read_file' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_file' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'get_srt_parts' too long (24 > 10) (lines 43-66)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_srt_parts' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'group_parts' too long (35 > 10) (lines 69-103)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'group_parts' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'group_values' too long (33 > 10) (lines 106-138)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'group_values' (line 106)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'process_file' too long (15 > 10) (lines 141-155)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_file' (line 141)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'remove_files' too long (14 > 10) (lines 158-171)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'remove_files' (line 158)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'remove_files' (line 158)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/files/operations.py
- Violation: Missing type hints on return type in 'read_file' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'create_file' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/simple-pytest/src/languages.py
- Violation: Function 'get_bcp47_tag' too long (14 > 10) (lines 35-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'get_bcp47_tag' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'get_bcp47_tag' (line 35)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in 'parse_languages' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'parse_languages' (line 56)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/path.py
- Violation: Missing one-line docstring for 'get_target_path' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'get_files' too long (12 > 10) (lines 19-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_files' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/post_processing.py
- Violation: Function 'remove_quoutes' too long (11 > 10) (lines 18-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'remove_quoutes' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'remove_newline_in_the_middle' too long (12 > 10) (lines 48-59)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'remove_newline_in_the_middle' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'process_text' too long (11 > 10) (lines 62-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_text' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/spinner/spinner.py
- Violation: Missing type hints on params: frames, return type in 'spin' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'spin' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'spinner' too long (49 > 10) (lines 24-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'spinner' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'spinner' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 25)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'decorator' too long (46 > 10) (lines 25-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: func, return type in 'decorator' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'decorator' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper_decrorator' detected (line 27)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'wrapper_decrorator' too long (42 > 10) (lines 27-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'wrapper_decrorator' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'wrapper_decrorator' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/timer.py
- Violation: Missing one-line docstring for 'timing_decorator' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 9)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/timestamp_utils.py
- Violation: Function 'to_timestamp' too long (13 > 10) (lines 10-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'to_timestamp' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'to_timedelta' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_timestamps' too long (16 > 10) (lines 35-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_timestamps' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/tracing/stratergies.py
- Violation: Missing type hints on return type in 'setup_logging' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/simple-pytest/src/transcription/transcription.py
- Violation: Missing one-line docstring for 'async_transcribe_audio' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'transcribe_audio' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'async_transcribe_file' too long (15 > 10) (lines 40-54)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'async_transcribe_file' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'transcribe_file' too long (15 > 10) (lines 57-71)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'transcribe_file' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/src/translation/translation.py
- Violation: Function 'split_by_breakpoints' too long (19 > 10) (lines 14-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'split_by_breakpoints' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'translate' too long (20 > 10) (lines 35-54)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'translate' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'async_translate' too long (34 > 10) (lines 57-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'async_translate' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'translate_srt_part' too long (15 > 10) (lines 93-107)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'translate_srt_part' (line 93)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'translate_srt_parts' (line 111)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'async_translate_srt_parts' (line 119)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple-pytest/tests/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/simple-pytest/tests/test_timestamp_utils.py
- Violation: Missing type hints on return type in 'test_always_returns_string' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_negative_duration' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_large_durations' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_to_timestamp_one_hour_two_minutes_three_seconds' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_to_timestamp_zero_time' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_to_timestamp_one_millisecond' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_to_timestamp_fifty_nine_seconds_nine_hundred_ninety_nine_milliseconds' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_microsecond_rounding' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/simple-pytest/tests/translation/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/simple-pytest/tests/translation/test_translation.py
- Violation: Missing type hints on return type in 'test_empty_list_of_collection' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_empty_list_of_breakpoints_with_one_element_collection' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'test_list_of_different_types' too long (15 > 10) (lines 19-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_list_of_different_types' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_list_of_different_types' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_breakpoint_out_of_bounds' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_breakpoints_higher_than_length' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_breakpoints_higher_than_length' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_translate_with_mock_openai' too long (37 > 10) (lines 53-89)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_translate_with_mock_openai' (line 53)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_translate_with_mock_openai' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/simple/before.py
- Violation: Function 'take_a_holiday' too long (17 > 10) (lines 14-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'pay_employee' too long (17 > 10) (lines 74-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'pay_employee' (line 74)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_notification' (line 119)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (18 > 10) (lines 128-145)
  - Minimal fix: Split into focused helpers; use early returns.
### 2025/simple/modular.py
- Violation: Function 'main' too long (17 > 10) (lines 8-24)
  - Minimal fix: Split into focused helpers; use early returns.
### 2025/simple/notification_fn.py
- Violation: Function 'take_a_holiday' too long (17 > 10) (lines 13-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'pay_employee' too long (17 > 10) (lines 73-89)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'pay_employee' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (17 > 10) (lines 100-116)
  - Minimal fix: Split into focused helpers; use early returns.
### 2025/simple/ops/company/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/simple/ops/company/company.py
- Violation: Missing one-line docstring for 'pay_employee' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/simple/ops/employees/types/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/simple/tests/test_notification.py
- Violation: Missing type hints on params: capsys, return type in 'test_send_email' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_send_email' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/singleton/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/singleton/basic_example.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cls, return type in '__new__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/singleton/instance_control.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/singleton/metaclass.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/singleton/singleton.py
- Violation: Missing type hints on params: cls, return type in '__call__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/singleton/singleton_multi.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/singleton/singleton_safe.py
- Violation: Function '__call__' too long (17 > 10) (lines 13-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: cls, return type in '__call__' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__call__' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/singleton/singleton_threading.py
- Violation: Missing type hints on return type in '__init__' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/singleton/singleton_threading_safe.py
- Violation: Missing type hints on return type in '__init__' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/solid/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/solid/class_based_report.py
- Violation: Missing one-line docstring for 'apply' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 65)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'generate' too long (13 > 10) (lines 70-82)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate' (line 70)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (22 > 10) (lines 91-112)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 91)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/solid/functional_report.py
- Violation: Missing one-line docstring for 'filter_sales' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'generate_report_data' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'write_report' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (17 > 10) (lines 66-82)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 66)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/solid/messy_report.py
- Violation: Function 'generate' too long (31 > 10) (lines 9-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/02_pathlib.py
- Violation: Function 'main' too long (11 > 10) (lines 5-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/03_functools.py
- Violation: Function 'main' too long (13 > 10) (lines 11-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/04_tomllib.py
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/05_graphlib.py
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/06_heapq.py
- Violation: Function 'main' too long (23 > 10) (lines 5-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/07_secrets.py
- Violation: Function 'main' too long (17 > 10) (lines 5-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/08_shutil.py
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/09_textwrap.py
- Violation: Function 'main' too long (17 > 10) (lines 5-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/10_itertools.py
- Violation: Function 'main' too long (26 > 10) (lines 5-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/standard/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/testtips/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/testtips/tests/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/testtips/tests/test_tips.py
- Violation: Function 'test_parametrized_temperatures' too long (16 > 10) (lines 18-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'test_parametrized_temperatures' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'fake_get' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'fake_get' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'raise_for_status' detected (line 23)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Nested function 'json' detected (line 26)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'test_temperature_raises_error' too long (13 > 10) (lines 36-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'test_temperature_raises_error' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'fake_get' detected (line 37)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'fake_get' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'raise_for_status' detected (line 39)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2025/testtips/tests/test_weather_fixture.py
- Violation: Missing one-line docstring for 'weather_service' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'fake_get' detected (line 10)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2025/testtips/tests/test_weather_mock.py
- Violation: Function 'test_get_temperature_with_mocking_monkeypatch' too long (13 > 10) (lines 10-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'test_get_temperature_with_mocking_monkeypatch' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'fake_get' detected (line 13)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'test_get_temperature_with_mocking' too long (11 > 10) (lines 25-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'test_get_temperature_with_mocking' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/testtips/tests/test_weather_patch.py
- Violation: Function 'test_get_temperature_with_monkeypatch' too long (15 > 10) (lines 7-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'test_get_temperature_with_monkeypatch' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'fake_get' detected (line 8)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'fake_get' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'raise_for_status' detected (line 10)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Nested function 'json' detected (line 13)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2025/testtips/tests/test_weather_refactor.py
- Violation: Missing one-line docstring for 'weather_service' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_weather_service_with_mock_http_client' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/testtips/weather.py
- Violation: Missing one-line docstring for 'get_temperature' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/testtips/weather_refactor.py
- Violation: Missing one-line docstring for 'get_temperature' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/typehints/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/typehints/generic_return.py
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/typescript/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/typescript/intersection.py
- Violation: Missing type hints on return type in '__init__' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/typescript/lokalise/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/typescript/lokalise/app.py
- Violation: Function 'get_translations' too long (15 > 10) (lines 27-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_translations' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: nrows, return type in 'load_data' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/typescript/protocols.py
- Violation: Missing type hints on return type in '__init__' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'start_trip' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/typescript/runtime_error.py
- Violation: Missing type hints on params: data, return type in 'process_data' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/workspaces/packages/api/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/workspaces/packages/api/main.py
- Violation: Missing type hints on return type in 'get_headlines' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
### 2025/workspaces/packages/cli/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/workspaces/packages/cli/main.py
- Violation: Function 'headlines' too long (11 > 10) (lines 18-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'headlines' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'headlines' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/workspaces/packages/core/src/core/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/workspaces/packages/core/src/core/news.py
- Violation: Missing one-line docstring for 'fetch_headlines' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2025/workspaces/packages/summarizer/src/summarizer/__init__.py
- Violation: Missing 'from __future__ import annotations' at module top
  - Minimal fix: Add as the first non-shebang/encoding line (after any module docstring).
### 2025/workspaces/packages/summarizer/src/summarizer/summarize.py
- Violation: Function 'summarize_text' too long (13 > 10) (lines 5-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'summarize_text' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.

## Project: 2022

Standards consulted: /home/jon/Work/CODE_STANDARDS.md

### 2022/ab_testing/from_config/gui.py
- Violation: Missing one-line docstring for '__init__' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (24 > 10) (lines 18-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'on_open' too long (11 > 10) (lines 43-53)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'on_open' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/ab_testing/from_config/main.py
- Violation: Missing type hints on return type in 'main' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/ab_testing/simple_feature_flag.py
- Violation: Missing one-line docstring for '__init__' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (24 > 10) (lines 18-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'on_open' too long (11 > 10) (lines 43-53)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'on_open' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 62)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/ab_testing/with_tracking/feature.py
- Violation: Missing one-line docstring for 'read_config' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/ab_testing/with_tracking/gui.py
- Violation: Missing one-line docstring for '__init__' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (32 > 10) (lines 20-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'on_open' too long (11 > 10) (lines 53-63)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'on_open' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/ab_testing/with_tracking/main.py
- Violation: Missing type hints on return type in 'main' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/adapter/adapter/main.py
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/adapter/adapter_partial/main.py
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/async/after-1/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/async/after-1/main.py
- Violation: Function 'main' too long (29 > 10) (lines 9-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/async/after-2/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/async/after-2/main.py
- Violation: Function 'main' too long (32 > 10) (lines 19-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/async/before/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/async/before/main.py
- Violation: Function 'main' too long (29 > 10) (lines 7-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/asyncio_gather.py
- Violation: Function 'main' too long (11 > 10) (lines 26-36)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/asyncio_iter.py
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/sync_to_async_before.py
- Violation: Missing one-line docstring for 'counter' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/sync_to_async_correct.py
- Violation: Missing one-line docstring for 'counter' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/asyncio_2/sync_to_async_wrong.py
- Violation: Missing one-line docstring for 'counter' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/bridge_pattern/with_abc/main.py
- Violation: Function 'main' too long (22 > 10) (lines 10-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/bridge_pattern/with_function/main.py
- Violation: Function 'main' too long (19 > 10) (lines 10-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/bridge_pattern/with_protocol/main.py
- Violation: Function 'main' too long (21 > 10) (lines 10-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/cicd/create_db.py
- Violation: Function 'main' too long (22 > 10) (lines 26-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/cicd/functions/main.py
- Violation: Function 'channel_api' too long (11 > 10) (lines 6-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'channel_api' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/cicd/functions/operations.py
- Violation: Function 'get_channel' too long (19 > 10) (lines 11-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'get_channel' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/cicd/functions/routes.py
- Violation: Missing type hints on return type in 'channel' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'index' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast/after/main.py
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/after/scrape/dir.py
- Violation: Function 'change_dir' too long (11 > 10) (lines 7-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'change_dir' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast/after/scrape/export.py
- Violation: Missing type hints on return type in 'export_data' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'export_data' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/after/scrape/fetch.py
- Violation: Missing one-line docstring for 'fetch_terms_from_doi' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'fetch_terms_from_pubid' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'fetch_terms_from_pdf_files' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/after/scrape/json.py
- Violation: Function 'download' too long (61 > 10) (lines 22-82)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'download' (line 22)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on params: item in 'get_data_entry' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'get_data_entry' (line 92)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/code_roast/after/scrape/pdf.py
- Violation: Multi-line docstring in 'compute_filtered_tokens' (line 24)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in '__init__' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'scrape' too long (35 > 10) (lines 46-80)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'scrape' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/after/scrape/scihub.py
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'download' too long (24 > 10) (lines 27-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'download' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'download' (line 27)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'enrich_scrape' too long (19 > 10) (lines 52-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'enrich_scrape' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'enrich_scrape' (line 52)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/code_roast/after/test_pdf.py
- Violation: Missing type hints on return type in 'test_filtered_tokens_empty' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_filtered_tokens_stop' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_filtered_tokens_stop' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast/before/main.py
- Violation: Import not at top of file (line 47)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 48)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 49)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 50)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 51)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 52)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 53)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 54)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 55)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 56)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 57)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 58)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 59)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 61)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 64)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 67)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 68)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 69)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 70)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 71)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 72)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 73)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Missing type hints on params: cls, slookup_code, return type in '__init_subclass__' (line 106)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__new__' too long (16 > 10) (lines 110-125)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: cls, return type in '__new__' (line 110)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in '__new__' (line 110)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'download' too long (25 > 10) (lines 137-161)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'download' (line 137)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'download' (line 137)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'enrich_scrape' too long (17 > 10) (lines 163-179)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'enrich_scrape' (line 163)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'enrich_scrape' (line 163)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'download' too long (62 > 10) (lines 187-248)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'download' (line 187)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on params: item in 'get_data_entry' (line 258)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'get_data_entry' (line 258)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'download' too long (21 > 10) (lines 271-291)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'download' (line 271)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'get_tokens' too long (11 > 10) (lines 293-303)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_tokens' (line 293)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on params: li in '_overlap' (line 305)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'get_target_words' too long (25 > 10) (lines 309-333)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'get_target_words' (line 309)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'get_bycatch_words' too long (22 > 10) (lines 335-356)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'get_bycatch_words' (line 335)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'get_bycatch_words' (line 335)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'get_research_words' too long (27 > 10) (lines 358-384)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'get_research_words' (line 358)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'get_wordscore' (line 386)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'change_dir' too long (11 > 10) (lines 417-427)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'change_dir' (line 417)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: cls, dlookup_code, return type in '__init_subclass__' (line 442)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__new__' too long (17 > 10) (lines 446-462)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: cls, target, return type in '__new__' (line 446)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__new__' (line 446)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 473)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'fetch_terms' (line 478)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'fetch_terms' (line 478)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 493)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 493)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'fetch_terms' too long (12 > 10) (lines 502-513)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'fetch_terms' (line 502)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'fetch_terms' (line 502)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 523)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 523)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'fetch_terms' (line 534)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'fetch_terms' (line 534)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'export' too long (11 > 10) (lines 548-558)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'export' (line 548)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'export' (line 548)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 561-571)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 561)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 561)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_battleship/after.py
- Violation: Function 'read_int' too long (15 > 10) (lines 16-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'to_string' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'read_guess' too long (13 > 10) (lines 61-73)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'turn' too long (11 > 10) (lines 76-86)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'play_game' too long (28 > 10) (lines 89-116)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 119)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_battleship/before.py
- Violation: Function '__init__' too long (12 > 10) (lines 16-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: players, return type in '__init__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: max_x, max_y, return type in 'create_matrix' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_matrix' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'print_board' too long (16 > 10) (lines 49-64)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: board_in, return type in 'print_board' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'print_board' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'user_input' too long (11 > 10) (lines 73-83)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'user_input' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'user_input' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'player_guesses' too long (21 > 10) (lines 92-112)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'player_guesses' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'player_guesses' (line 92)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'game_logic' too long (23 > 10) (lines 119-141)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'game_logic' (line 119)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'game_logic' (line 119)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 148-158)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 148)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 148)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'battleship_run' too long (13 > 10) (lines 167-179)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'battleship_run' (line 167)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'battleship_run' (line 167)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_rpsls/after/cli.py
- Violation: Function 'pick_player_entity' too long (11 > 10) (lines 12-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'pick_player_entity' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'display_rules' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'display_scores' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_rpsls/after/game.py
- Violation: Function 'turn' too long (17 > 10) (lines 16-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'turn' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'play' too long (12 > 10) (lines 34-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'play' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'play' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_rpsls/after/rules.py
- Violation: Function 'get_winner' too long (15 > 10) (lines 20-34)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/code_roast_rpsls/after/ui.py
- Violation: Multi-line docstring in 'pick_player_entity' (line 8)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'pick_cpu_entity' (line 16)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'display_current_round' (line 30)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/code_roast_rpsls/before/game.py
- Violation: Function '__init__' too long (19 > 10) (lines 11-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'get_user_input' too long (18 > 10) (lines 36-53)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_user_input' (line 36)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'get_cpu_input' (line 55)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'display_current_round' (line 64)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'display_round_winner' (line 78)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'do_turn' too long (17 > 10) (lines 88-104)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_user_name' (line 107)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in 'play' (line 116)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast_rpsls/before/rules.py
- Violation: Function 'get_winner' too long (23 > 10) (lines 52-74)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'get_winner' (line 52)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/code_roast_rpsls/before/scoreboard.py
- Violation: Missing type hints on return type in 'register_player' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'display_scores' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'display_scores' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/code_roast_tower_defense/after/TowerDefense.py
- Violation: Missing type hints on return type in '__init__' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'initialize' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'initialize' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (36 > 10) (lines 83-118)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 83)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 83)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'paint' too long (13 > 10) (lines 120-132)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'paint' (line 120)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 120)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'set_state' (line 134)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 139)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'loadMap' too long (20 > 10) (lines 143-162)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: mapName, return type in 'loadMap' (line 143)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'loadMap' (line 143)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'saveMap' (line 164)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'saveMap' (line 164)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 171)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 174)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (12 > 10) (lines 179-190)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 179)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 179)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'getWave' (line 192)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'getWave' (line 192)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'findSpawn' too long (15 > 10) (lines 202-216)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'findSpawn' (line 202)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'findSpawn' (line 202)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'move' too long (12 > 10) (lines 218-229)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'move' (line 218)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 218)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'decideMove' too long (47 > 10) (lines 231-277)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'decideMove' (line 231)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'decideMove' (line 231)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'spawnMonster' (line 279)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update' too long (11 > 10) (lines 284-294)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 284)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 284)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 296)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 301)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 301)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'checkPress' (line 319)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'checkPress' (line 319)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'paint' (line 326)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 326)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 338)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: click, x, y, return type in 'checkPress' (line 344)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 350)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 353)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, myType, return type in '__init__' (line 358)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 362)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 368)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 371)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pressed' (line 371)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 380)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 383)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 390)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 393)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pressed' (line 393)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 402)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 402)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: click, x, y, return type in 'buttonsCheck' (line 411)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'buttonsCheck' (line 411)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'displaySpecific' too long (60 > 10) (lines 418-477)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'displaySpecific' (line 418)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'displaySpecific' (line 418)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'displayGeneric' too long (14 > 10) (lines 479-492)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'displayGeneric' (line 479)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'displayGeneric' (line 479)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 496)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 496)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 506)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'paint' (line 510)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (20 > 10) (lines 518-537)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: game, return type in '__init__' (line 518)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 518)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'onselect' (line 539)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'onselect' (line 539)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (22 > 10) (lines 548-569)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 548)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 548)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'clicked' (line 571)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event, return type in 'released' (line 576)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'motion' too long (21 > 10) (lines 581-601)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: event, return type in 'motion' (line 581)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'motion' (line 581)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (15 > 10) (lines 603-617)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 603)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 603)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'paint' too long (21 > 10) (lines 619-639)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 619)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 619)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 643)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 646)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 649)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 654)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 657)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 660)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, return type in '__init__' (line 665)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 665)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 675)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 675)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'gotMonster' (line 684)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 688)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, target, return type in '__init__' (line 693)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 699)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 699)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'checkHit' (line 706)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, target, slow, return type in '__init__' (line 712)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'gotMonster' (line 718)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, angle, givenRange, return type in '__init__' (line 726)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 726)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'checkHit' (line 737)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'checkHit' (line 737)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'gotMonster' (line 744)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 750)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 750)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (11 > 10) (lines 762-772)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 762)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 762)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 774)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'upgrade' (line 777)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'upgrade' (line 777)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'sold' (line 785)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paintSelect' (line 788)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paintSelect' (line 788)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 798)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 803)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 803)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 810)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 815)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'prepareShot' too long (27 > 10) (lines 821-847)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'prepareShot' (line 821)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'prepareShot' (line 821)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 851)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 851)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'nextLevel' (line 861)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'nextLevel' (line 861)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'shoot' too long (12 > 10) (lines 870-881)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'shoot' (line 870)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'shoot' (line 870)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 885)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 885)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 894)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 899)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 899)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 909)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 916)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 916)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 925)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'shoot' (line 925)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (18 > 10) (lines 934-951)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 934)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 934)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 953)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 958)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 958)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'positionFormula' too long (26 > 10) (lines 968-993)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: distance, return type in 'positionFormula' (line 968)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'positionFormula' (line 968)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 995)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'gotThrough' (line 1000)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'die' (line 1005)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'paint' too long (18 > 10) (lines 1009-1026)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 1009)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 1009)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1030)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1030)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1041)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1041)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1050)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1058)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1058)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1067)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'killed' (line 1067)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1076)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1076)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1085)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'killed' (line 1085)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1096)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1096)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1107)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1107)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (11 > 10) (lines 1118-1128)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1118)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1118)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'hoveredOver' too long (20 > 10) (lines 1130-1149)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: click, game, return type in 'hoveredOver' (line 1130)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'hoveredOver' (line 1130)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 1151)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: draw, return type in 'paint' (line 1154)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1162)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1167)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1173)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 1178)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast_tower_defense/after/game.py
- Violation: Missing type hints on return type in 'update' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'paint' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (24 > 10) (lines 15-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_object' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'remove_object' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'run' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_run' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_run' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'end' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'paint' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_roast_tower_defense/before/TowerDefense.py
- Violation: Function '__init__' too long (35 > 10) (lines 60-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'run' (line 96)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 96)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'end' (line 105)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'update' too long (43 > 10) (lines 108-150)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 108)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 108)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'paint' too long (17 > 10) (lines 152-168)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'paint' (line 152)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 152)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 172)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'loadMap' too long (20 > 10) (lines 176-195)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: mapName, return type in 'loadMap' (line 176)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'loadMap' (line 176)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'saveMap' (line 197)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'saveMap' (line 197)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 204)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (13 > 10) (lines 209-221)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: game, return type in '__init__' (line 209)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 209)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'getWave' (line 223)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'getWave' (line 223)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'findSpawn' too long (15 > 10) (lines 234-248)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'findSpawn' (line 234)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'findSpawn' (line 234)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'move' too long (12 > 10) (lines 250-261)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'move' (line 250)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 250)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'decideMove' too long (47 > 10) (lines 263-309)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'decideMove' (line 263)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'decideMove' (line 263)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'spawnMonster' (line 311)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 316)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 316)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 328)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 328)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: click, x, y, return type in 'checkPress' (line 336)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 341)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 341)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 353)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: click, x, y, return type in 'checkPress' (line 359)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 365)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 368)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, myType, return type in '__init__' (line 373)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 377)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 383)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 386)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pressed' (line 386)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 395)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 398)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, xTwo, yTwo, return type in '__init__' (line 405)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'pressed' (line 408)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pressed' (line 408)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 417)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 417)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: click, x, y, return type in 'buttonsCheck' (line 426)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'buttonsCheck' (line 426)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'displaySpecific' too long (60 > 10) (lines 433-492)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'displaySpecific' (line 433)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'displaySpecific' (line 433)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'displayGeneric' too long (14 > 10) (lines 494-507)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'displayGeneric' (line 494)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'displayGeneric' (line 494)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: game, return type in '__init__' (line 511)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 511)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 521)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'paint' (line 525)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function '__init__' too long (20 > 10) (lines 533-552)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: game, return type in '__init__' (line 533)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 533)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'onselect' (line 554)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'onselect' (line 554)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (22 > 10) (lines 563-584)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: game, return type in '__init__' (line 563)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 563)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'clicked' (line 586)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event, return type in 'released' (line 591)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'motion' too long (21 > 10) (lines 596-616)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: event, return type in 'motion' (line 596)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'motion' (line 596)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (15 > 10) (lines 618-632)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 618)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 618)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'paint' too long (21 > 10) (lines 634-654)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 634)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 634)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 658)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 661)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 664)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 669)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 672)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 675)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, return type in '__init__' (line 680)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 680)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 690)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 690)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'gotMonster' (line 701)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 705)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, target, return type in '__init__' (line 710)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 716)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'checkHit' (line 721)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, target, slow, return type in '__init__' (line 727)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'gotMonster' (line 733)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, damage, speed, angle, givenRange, return type in '__init__' (line 741)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 741)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'checkHit' (line 752)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'checkHit' (line 752)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'gotMonster' (line 759)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 765)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 765)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (11 > 10) (lines 774-784)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 774)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 774)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 786)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'upgrade' (line 789)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'upgrade' (line 789)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'sold' (line 797)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: canvas, return type in 'paintSelect' (line 800)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paintSelect' (line 800)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 810)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 815)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 815)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 822)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 827)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'prepareShot' too long (27 > 10) (lines 833-859)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'prepareShot' (line 833)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'prepareShot' (line 833)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 863)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 863)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'nextLevel' (line 873)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'nextLevel' (line 873)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'shoot' too long (12 > 10) (lines 882-893)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'shoot' (line 882)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'shoot' (line 882)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 897)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 897)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 906)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 911)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 911)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 921)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, gridx, gridy, return type in '__init__' (line 928)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 928)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'shoot' (line 937)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'shoot' (line 937)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (18 > 10) (lines 946-963)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 946)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 946)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 965)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'move' (line 970)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'move' (line 970)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'positionFormula' too long (26 > 10) (lines 980-1005)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: distance, return type in 'positionFormula' (line 980)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'positionFormula' (line 980)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1007)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'gotThrough' (line 1012)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'die' (line 1017)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'paint' too long (18 > 10) (lines 1021-1038)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: canvas, return type in 'paint' (line 1021)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'paint' (line 1021)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1042)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1042)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1053)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1053)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1062)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1070)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1070)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1079)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'killed' (line 1079)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1088)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1088)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'killed' (line 1097)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'killed' (line 1097)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1108)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1108)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: distance, return type in '__init__' (line 1119)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1119)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (11 > 10) (lines 1130-1140)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1130)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 1130)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'hoveredOver' too long (20 > 10) (lines 1142-1161)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: click, game, return type in 'hoveredOver' (line 1142)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'hoveredOver' (line 1142)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update' (line 1163)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: draw, return type in 'paint' (line 1166)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1174)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1179)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: x, y, blockNumber, gridx, gridy, return type in '__init__' (line 1185)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/code_smells/after.py
- Violation: Function 'payout_a_holiday' too long (11 > 10) (lines 59-69)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (14 > 10) (lines 111-124)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/code_smells/before.py
- Violation: Function 'take_a_holiday' too long (20 > 10) (lines 21-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'pay_employee' too long (11 > 10) (lines 92-102)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (14 > 10) (lines 105-118)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/command_transaction_vs_state/with_state/banking/commands.py
- Violation: Missing one-line docstring for 'execute' (line 85)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_transaction_vs_state/with_state/banking/controller.py
- Violation: Missing one-line docstring for 'undo' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'redo' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_transaction_vs_state/with_state/main.py
- Violation: Function 'main' too long (39 > 10) (lines 7-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_transaction_vs_state/with_transaction/banking/bank.py
- Violation: Missing type hints on return type in 'clear_cache' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/command_transaction_vs_state/with_transaction/main.py
- Violation: Function 'main' too long (43 > 10) (lines 7-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_with_undo/after/banking/commands.py
- Violation: Missing one-line docstring for 'execute' (line 85)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_with_undo/after/banking/controller.py
- Violation: Missing one-line docstring for 'undo' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'redo' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_with_undo/after/main.py
- Violation: Function 'main' too long (39 > 10) (lines 7-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/command_with_undo/before/main.py
- Violation: Function 'main' too long (20 > 10) (lines 5-24)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/dataset.py
- Violation: Missing type hints on return type in '__init__' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__len__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_x' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_x' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'preprocess_x' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_y' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_y' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'create_dataloader' too long (17 > 10) (lines 62-78)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_dataloader' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/load_data.py
- Violation: Function 'load_image_data' too long (20 > 10) (lines 18-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_image_data' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_label_data' too long (17 > 10) (lines 40-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_label_data' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/metrics.py
- Violation: Missing type hints on return type in 'update' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/configs/after/ds/models.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/runner.py
- Violation: Function '__init__' too long (17 > 10) (lines 15-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'avg_accuracy' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run' too long (13 > 10) (lines 37-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '_run_single' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '_run_single' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_run_single' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'reset' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run_epoch' too long (22 > 10) (lines 73-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run_epoch' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run_epoch' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/tensorboard.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/tracking.py
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_stage' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/ds/utils.py
- Violation: Missing one-line docstring for 'create_experiment_log_dir' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_from_existing' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/main.py
- Violation: Function 'main' too long (49 > 10) (lines 18-66)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/after/parse_raw_data.py
- Violation: Function 'main' too long (12 > 10) (lines 24-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'make_tree' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/dataset.py
- Violation: Missing type hints on return type in '__init__' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__len__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_x' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_x' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'preprocess_x' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_y' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_y' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'create_dataloader' too long (11 > 10) (lines 62-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_dataloader' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/load_data.py
- Violation: Function 'load_image_data' too long (20 > 10) (lines 18-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_image_data' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_label_data' too long (17 > 10) (lines 40-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_label_data' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/metrics.py
- Violation: Missing type hints on return type in 'update' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/configs/before/ds/models.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/runner.py
- Violation: Function '__init__' too long (17 > 10) (lines 15-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'avg_accuracy' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run' too long (13 > 10) (lines 37-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '_run_single' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '_run_single' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_run_single' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'reset' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run_epoch' too long (22 > 10) (lines 73-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run_epoch' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run_epoch' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/tensorboard.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/tracking.py
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_stage' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/ds/utils.py
- Violation: Missing one-line docstring for 'create_experiment_log_dir' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_from_existing' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/main.py
- Violation: Function 'main' too long (36 > 10) (lines 25-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/parse_raw_data.py
- Violation: Function 'main' too long (12 > 10) (lines 24-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'make_tree' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/configs/before/plot.py
- Violation: Function 'load' too long (14 > 10) (lines 26-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'sample' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'plot' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'plot' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/context_manager/sqlite.py
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/context_manager/sqlite_context.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__enter__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__exit__' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/context_manager/sqlite_context_async.py
- Violation: Missing type hints on return type in 'main' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/context_manager/sqlite_context_decorator.py
- Violation: Missing type hints on return type in 'open_db' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'open_db' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/coupling/Introduce_abstraction.py
- Violation: Function '__init__' too long (18 > 10) (lines 27-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'send_message' too long (22 > 10) (lines 54-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_message' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/inheritance.py
- Violation: Missing one-line docstring for '__init__' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'find_hits' too long (14 > 10) (lines 20-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'find_hits' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/inheritance_after.py
- Violation: Missing one-line docstring for 'create_elastic_client' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'find_hits' too long (14 > 10) (lines 21-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'find_hits' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/intimacy_after.py
- Violation: Function 'generate_breadcrumbs' too long (11 > 10) (lines 27-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_breadcrumbs' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/intimacy_before.py
- Violation: Function 'generate_breadcrumbs' too long (16 > 10) (lines 27-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_breadcrumbs' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/separate_creation.py
- Violation: Function '__init__' too long (14 > 10) (lines 12-25)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'send_message' too long (20 > 10) (lines 35-54)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_message' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/coupling/separate_creation_after.py
- Violation: Function 'create_mime_multipart' too long (16 > 10) (lines 12-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_mime_multipart' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '__init__' too long (14 > 10) (lines 31-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '__init__' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'send_message' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part1/src/components/bar_chart.py
- Violation: Function 'render' too long (18 > 10) (lines 11-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_bar_chart' detected (line 18)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'update_bar_chart' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part1/src/components/layout.py
- Violation: Function 'create_layout' too long (15 > 10) (lines 7-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_layout' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part1/src/components/nation_dropdown.py
- Violation: Function 'render' too long (27 > 10) (lines 8-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_nations' detected (line 15)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part2/main.py
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part2/src/components/bar_chart.py
- Violation: Function 'render' too long (37 > 10) (lines 11-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_bar_chart' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'update_bar_chart' too long (26 > 10) (lines 20-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_bar_chart' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'create_pivot_table' detected (line 28)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'create_pivot_table' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part2/src/components/category_dropdown.py
- Violation: Function 'render' too long (34 > 10) (lines 10-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_categories' detected (line 22)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part2/src/components/layout.py
- Violation: Function 'create_layout' too long (18 > 10) (lines 13-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_layout' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part2/src/components/month_dropdown.py
- Violation: Function 'render' too long (32 > 10) (lines 10-41)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_months' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part2/src/components/pie_chart.py
- Violation: Function 'render' too long (30 > 10) (lines 11-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_pie_chart' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'update_pie_chart' too long (19 > 10) (lines 20-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_pie_chart' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part2/src/components/year_dropdown.py
- Violation: Function 'render' too long (28 > 10) (lines 10-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_years' detected (line 18)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part2/src/data/loader.py
- Violation: Function 'load_transaction_data' too long (14 > 10) (lines 13-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_transaction_data' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/main.py
- Violation: Function 'main' too long (13 > 10) (lines 14-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/components/bar_chart.py
- Violation: Function 'render' too long (28 > 10) (lines 12-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_bar_chart' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'update_bar_chart' too long (17 > 10) (lines 21-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_bar_chart' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/components/category_dropdown.py
- Violation: Function 'render' too long (30 > 10) (lines 11-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_categories' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part3/src/components/layout.py
- Violation: Function 'create_layout' too long (18 > 10) (lines 14-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_layout' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/components/month_dropdown.py
- Violation: Function 'render' too long (28 > 10) (lines 11-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_months' detected (line 19)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part3/src/components/pie_chart.py
- Violation: Function 'render' too long (27 > 10) (lines 11-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'update_pie_chart' detected (line 20)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'update_pie_chart' too long (16 > 10) (lines 20-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_pie_chart' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/components/year_dropdown.py
- Violation: Function 'render' too long (25 > 10) (lines 11-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'render' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'select_all_years' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/dash_tutorial/part3/src/data/loader.py
- Violation: Missing one-line docstring for 'convert_date_locale' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'date_repr' detected (line 32)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'translate_category_language' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'translate' detected (line 40)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'load_transaction_data' too long (18 > 10) (lines 51-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_transaction_data' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dash_tutorial/part3/src/data/source.py
- Violation: Function 'filter' too long (16 > 10) (lines 16-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'filter' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_pivot_table' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/dataclasses_revisited/dataclasses_example.py
- Violation: Missing type hints on return type in '__init__' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/dataclasses_revisited/kw_only.py
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/dataclasses_revisited/slots.py
- Violation: Missing type hints on return type in 'get_set_delete' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/dataset.py
- Violation: Missing type hints on return type in '__init__' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__len__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_x' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_x' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'preprocess_x' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_y' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_y' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'create_dataloader' too long (11 > 10) (lines 62-72)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_dataloader' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/load_data.py
- Violation: Function 'load_image_data' too long (20 > 10) (lines 18-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_image_data' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_label_data' too long (17 > 10) (lines 40-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load_label_data' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/metrics.py
- Violation: Missing type hints on return type in 'update' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/datascience_tips/after/ds/models.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/runner.py
- Violation: Function '__init__' too long (17 > 10) (lines 15-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'avg_accuracy' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run' too long (13 > 10) (lines 37-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function '_run_single' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in '_run_single' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_run_single' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'reset' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'run_epoch' too long (22 > 10) (lines 73-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run_epoch' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run_epoch' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/tensorboard.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/tracking.py
- Violation: Missing type hints on return type in 'set_stage' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_stage' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_validate_log_dir' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/ds/utils.py
- Violation: Missing one-line docstring for 'create_experiment_log_dir' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_from_existing' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/main.py
- Violation: Function 'main' too long (36 > 10) (lines 25-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/parse_raw_data.py
- Violation: Function 'main' too long (12 > 10) (lines 24-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'make_tree' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/after/plot.py
- Violation: Function 'load' too long (14 > 10) (lines 26-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'load' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'sample' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'plot' too long (15 > 10) (lines 51-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'plot' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/dataset.py
- Violation: Missing type hints on return type in '__init__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__len__' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: idx in '__getitem__' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_x' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_x' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'preprocess_x' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'get_y' (line 54)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'preprocess_y' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_train_dataloader' (line 64)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'get_test_dataloader' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/load_data.py
- Violation: Function 'load_test_data' too long (23 > 10) (lines 20-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'load_test_data' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_test_data' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_train_data' too long (24 > 10) (lines 45-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'load_train_data' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_train_data' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_test_labels' too long (18 > 10) (lines 71-88)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'load_test_labels' (line 71)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_test_labels' (line 71)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'load_train_labels' too long (18 > 10) (lines 91-108)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'load_train_labels' (line 91)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'load_train_labels' (line 91)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/metrics.py
- Violation: Missing type hints on return type in '__init__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__str__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'reset' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/datascience_tips/before/src/models.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'forward' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'forward' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/tracking.py
- Violation: Missing type hints on return type in 'add_batch_metric' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_hparams' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_batch_metrics' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metrics' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: create, return type in '__init__' (line 50)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_stage' (line 55)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'flush' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: log_dir, create, return type in '_validate_log_dir' (line 63)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_log_dir' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_batch_metric' (line 72)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_metric' (line 76)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_epoch_confusion_matrix' (line 80)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_confusion_matrix' (line 92)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_hparams' (line 99)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: metrics, return type in '_validate_hparam_metric_keys' (line 104)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_validate_hparam_metric_keys' (line 104)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/before/src/utils.py
- Violation: Missing type hints on params: parents in 'generate_tensorboard_experiment_directory' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: root, return type in 'create_from_missing' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: root, return type in 'create_from_existing' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_from_existing' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datascience_tips/compose_example.py
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datetime/datetime_basic.py
- Violation: Function 'main' too long (16 > 10) (lines 6-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datetime/datetime_tz.py
- Violation: Function 'main' too long (15 > 10) (lines 7-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/datetime/pendulum_example.py
- Violation: Function 'main' too long (57 > 10) (lines 5-61)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/encapsulation/customer.py
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '_send_welcome_email' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '_send_welcome_email' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/encapsulation/order.py
- Violation: Missing type hints on return type in 'add_item' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/after/main.py
- Violation: Function 'main' too long (26 > 10) (lines 9-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/even_more_code_smells/after/pos/order.py
- Violation: Missing type hints on return type in 'set_status' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/after/pos/payment.py
- Violation: Missing type hints on return type in '__init__' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/after/pos/system.py
- Violation: Missing type hints on return type in '__init__' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/before/main.py
- Violation: Function 'main' too long (14 > 10) (lines 6-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/even_more_code_smells/before/pos/order.py
- Violation: Missing type hints on return type in 'set_status' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/even_more_code_smells/before/pos/payment.py
- Violation: Missing type hints on return type in '__init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_payment' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/even_more_code_smells/before/pos/system.py
- Violation: Missing type hints on return type in '__init__' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'register_order' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/f_strings/main.py
- Violation: Missing type hints on return type in '__str__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (112 > 10) (lines 15-126)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/f_strings/speed.py
- Violation: Missing type hints on return type in 'perc_format' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'str_format' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'f_string' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'template' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (30 > 10) (lines 33-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/before/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/before/main.py
- Violation: Function '__init__' too long (14 > 10) (lines 16-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_ui' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'toggle' too long (19 > 10) (lines 41-59)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'toggle' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'display_status' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 70)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/before/network/connection.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'connect' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'send' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/with_controller/gui.py
- Violation: Function '__init__' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_ui' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_controller/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/with_controller/iot_controller.py
- Violation: Missing one-line docstring for 'get_status' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'power_speaker' too long (15 > 10) (lines 18-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'power_speaker' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_controller/main.py
- Violation: Function 'main' too long (14 > 10) (lines 11-24)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_controller/network/connection.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'connect' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'send' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/with_facade/gui.py
- Violation: Function '__init__' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'create_ui' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_facade/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/facade/with_facade/iot_facade.py
- Violation: Function 'power_speaker' too long (13 > 10) (lines 15-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'power_speaker' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_facade/main.py
- Violation: Missing one-line docstring for 'main' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/facade/with_facade/network/connection.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'connect' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'send' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/factory_pattern/after.py
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 71)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 81)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'read_factory' too long (13 > 10) (lines 130-142)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (15 > 10) (lines 145-159)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/factory_pattern/before.py
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: video_data, return type in 'prepare_export' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 71)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: audio_data, return type in 'prepare_export' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 81)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (33 > 10) (lines 85-117)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/factory_pythonic/before.py
- Violation: Function 'do_export' too long (15 > 10) (lines 148-162)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 165)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 165)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/factory_pythonic/with_dataclasses.py
- Violation: Missing type hints on return type in 'prepare_export' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 45)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 55)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 65)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 75)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'do_export' too long (11 > 10) (lines 118-128)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 131)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/factory_pythonic/with_protocol.py
- Violation: Missing type hints on return type in 'prepare_export' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 52)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 62)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 72)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 79)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 82)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'do_export' too long (15 > 10) (lines 147-161)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 164)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/factory_pythonic/with_tuple.py
- Violation: Missing type hints on return type in 'prepare_export' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 54)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'prepare_export' (line 74)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'do_export' (line 77)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'do_export' too long (13 > 10) (lines 100-112)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 115)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/func_v1.py
- Violation: Missing one-line docstring for 'read_greeting' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/func_takeaways/func_v2.py
- Violation: Missing one-line docstring for 'read_greeting' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/func_v3.py
- Violation: Missing one-line docstring for 'read_greeting' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/immutable_examples.py
- Violation: Function 'main' too long (21 > 10) (lines 5-25)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/oop_v1.py
- Violation: Missing one-line docstring for '__init__' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/func_takeaways/oop_v2.py
- Violation: Function 'main' too long (14 > 10) (lines 19-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/1_do_one_thing_after.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 6-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 7)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'validate_card' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 38-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/1_do_one_thing_before.py
- Violation: Function 'validate_card' too long (17 > 10) (lines 16-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'validate_card' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 17)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (11 > 10) (lines 35-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/2_separate_cmd_query.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 6-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 7)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (11 > 10) (lines 37-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 37)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/3_keyword_arguments.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 6-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 7)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (15 > 10) (lines 34-48)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/4_minimal_arguments.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 7-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 8)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'main' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/5_create_use_before.py
- Violation: Missing one-line docstring for 'order_food' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/6_boolean_flag_after.py
- Violation: Missing one-line docstring for 'payout_holiday' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/functions/6_boolean_flag_before.py
- Violation: Function 'take_a_holiday' too long (14 > 10) (lines 23-36)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'take_a_holiday' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/google_python/2_imports/main.py
- Violation: Missing type hints on return type in 'main' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/google_python/2_imports/my_package/my_module.py
- Violation: Missing type hints on return type in 'my_function' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/google_python/3_list_comprehensions.py
- Violation: Missing one-line docstring for 'better' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'what_the' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/google_python/4_default_arguments.py
- Violation: Missing type hints on return type in 'compute_total_price' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'oops' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/google_python/5_properties.py
- Violation: Missing type hints on return type in 'add_item' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (15 > 10) (lines 28-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/google_python/6_getters_setters.py
- Violation: Missing type hints on return type in 'add_item' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'set_payment_status' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (15 > 10) (lines 50-64)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 50)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/google_python/7_lexical_scoping.py
- Violation: Function 'my_function' too long (11 > 10) (lines 4-14)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'my_function' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'my_function' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'internal_function' detected (line 7)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'internal_function' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/google_python/8_exception_handling.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'connect_to_next_port' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/mvc/controller.py
- Violation: Missing type hints on params: event in 'add_task' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'delete_task' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/gui_architecture/mvc/view.py
- Violation: Missing one-line docstring for '__init__' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (24 > 10) (lines 20-43)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_task' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_task_list' (line 68)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/mvp/presenter.py
- Violation: Missing type hints on params: event in 'handle_add_task' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'handle_delete_task' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/gui_architecture/mvp/view.py
- Violation: Missing type hints on params: event in 'handle_add_task' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'handle_delete_task' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'init_ui' too long (26 > 10) (lines 21-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'init_ui' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_task' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_task_list' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/mvvm/model.py
- Violation: Missing one-line docstring for 'create_model' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/mvvm/viewmodel.py
- Violation: Import not at top of file (line 5)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 6)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Import not at top of file (line 8)
  - Minimal fix: Move imports above executable statements (keep module imports together).
- Violation: Missing one-line docstring for '__init__' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'on_add_task' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'on_delete_task' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/gui_architecture/simple.py
- Violation: Missing one-line docstring for '__init__' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (26 > 10) (lines 27-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'add_task' (line 54)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_select_task' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 67)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/office.py
- Violation: Function 'generate_random_team' too long (14 > 10) (lines 20-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'fire_random_employee' too long (13 > 10) (lines 36-48)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/hypothesis_testing/office_before.py
- Violation: Function 'generate_random_team' too long (11 > 10) (lines 20-30)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/hypothesis_testing/strategies.py
- Violation: Function 'main' too long (11 > 10) (lines 5-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/hypothesis_testing/test/generated/test_office_1.py
- Violation: Missing type hints on params: size, return type in 'test_fuzz_generate_random_team' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/test/generated/test_office_2.py
- Violation: Missing type hints on params: team, return type in 'test_fuzz_fire_random_employee' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/test/test_ascii.py
- Violation: Missing type hints on return type in 'test_decode_inverts_encode' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_list_length' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/test/test_office.py
- Violation: Missing type hints on return type in 'test_team_size' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_team_has_ceo' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_fire_employee' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/hypothesis_testing/test/test_office_v1.py
- Violation: Missing type hints on return type in 'test_team_size' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_team_has_ceo' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_fire_employee' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/itertools/iterator_abstraction.py
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/itertools/iterator_basics.py
- Violation: Function 'main' too long (35 > 10) (lines 4-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/itertools/itertools_examples.py
- Violation: Function 'main' too long (54 > 10) (lines 5-58)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/more_code_smells/after.py
- Violation: Function 'register_vehicle' too long (16 > 10) (lines 111-126)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (22 > 10) (lines 139-160)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 139)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/oop_done_well/abuse_after.py
- Violation: Missing type hints on return type in 'main' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/oop_done_well/abuse_before.py
- Violation: Missing type hints on params: cls, return type in '__new__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/oop_done_well/di_before.py
- Violation: Missing one-line docstring for 'order_food' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/partial_functions/strategy_before.py
- Violation: Missing one-line docstring for 'run' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 67-77)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 67)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/partial_functions/strategy_fn.py
- Violation: Missing one-line docstring for 'run' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/partial_functions/strategy_fn_closure.py
- Violation: Missing one-line docstring for 'should_buy_avg_closure' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'should_buy_avg' detected (line 17)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'should_sell_avg_closure' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'should_sell_avg' detected (line 25)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'should_buy_minmax_closure' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'should_buy_minmax' detected (line 33)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'should_sell_minmax_closure' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'should_sell_minmax' detected (line 41)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'run' (line 56)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 66-77)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 66)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/partial_functions/strategy_fn_partial.py
- Violation: Missing one-line docstring for 'run' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pathlib/examples.py
- Violation: Function 'main' too long (70 > 10) (lines 6-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pathlib/pydantic_example.py
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/plugin_system/after/example.py
- Violation: Function 'main' too long (21 > 10) (lines 38-58)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/plugin_system/before/example.py
- Violation: Function 'main' too long (23 > 10) (lines 38-60)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/protocols_abc/abc/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/protocols_abc/abc/main.py
- Violation: Function 'main' too long (32 > 10) (lines 8-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/protocols_abc/protocol/iot/service.py
- Violation: Missing type hints on return type in 'generate_id' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/protocols_abc/protocol/main.py
- Violation: Function 'main' too long (33 > 10) (lines 13-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pulumi/basic_project/__main__.py
- Violation: Function 'main' too long (32 > 10) (lines 9-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pulumi/cloud_func/functions/main.py
- Violation: Missing type hints on return type in 'name' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'hello_name' too long (11 > 10) (lines 28-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'hello_name' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'hello_name' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pulumi/cloud_run_v2/__main__.py
- Violation: Missing one-line docstring for 'build_image' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_cloud_run_service' too long (22 > 10) (lines 25-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_cloud_run_service' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_noauth_iam_policy' too long (16 > 10) (lines 49-64)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_noauth_iam_policy' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (18 > 10) (lines 67-84)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 67)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/pydantic_example/example.py
- Violation: Missing type hints on params: cls, values, return type in 'check_isbn_10_or_13' (line 50)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'isbn_10_valid' too long (16 > 10) (lines 61-76)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: cls, value in 'isbn_10_valid' (line 61)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Nested function 'char_to_int' detected (line 67)
  - Minimal fix: Lift helper to module level; keep functions small.
### 2022/python311/classtest.py
- Violation: Missing type hints on return type in 'get_set_delete' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/python311/dijkstra.py
- Violation: Missing one-line docstring for 'min_dist' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'dijkstra' too long (20 > 10) (lines 21-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'dijkstra' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (15 > 10) (lines 43-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/python311/exception_notes.py
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/python311/self_type.py
- Violation: Missing type hints on return type in '__str__' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/01_catch_all_exceptions/after.py
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/01_catch_all_exceptions/before.py
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/02_property/after.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/02_property/before.py
- Violation: Missing type hints on return type in 'main' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/03_function_names/after.py
- Violation: Missing one-line docstring for 'read_age' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'evaluate_age' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/03_function_names/before.py
- Violation: Missing one-line docstring for 'second_step' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'final_step' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/04_keyword_args/after.py
- Violation: Function 'main' too long (11 > 10) (lines 16-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/04_keyword_args/before.py
- Violation: Function 'main' too long (11 > 10) (lines 16-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/05_type_alias/after.py
- Violation: Missing one-line docstring for 'run' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 41-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/05_type_alias/before.py
- Violation: Missing one-line docstring for 'run' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 39-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/06_private/after.py
- Violation: Missing type hints on return type in '__post_init__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (12 > 10) (lines 26-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/06_private/before.py
- Violation: Missing type hints on return type in '__post_init__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (12 > 10) (lines 26-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/07_config_file/after.py
- Violation: Missing type hints on return type in 'load_data' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'train_model' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/07_config_file/before.py
- Violation: Missing type hints on return type in 'load_data' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'setup_logging' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'train_model' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/08_special_cases/after.py
- Violation: Function 'place_a_guess' too long (13 > 10) (lines 5-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (13 > 10) (lines 20-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/08_special_cases/before.py
- Violation: Function 'place_a_guess' too long (16 > 10) (lines 5-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (13 > 10) (lines 23-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/09_wildcard_imports/after.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/09_wildcard_imports/before.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/10_main_function/after.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/11_subclasses/before.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/12_dep_injection/before.py
- Violation: Missing one-line docstring for 'order_food' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/14_dataclass/after.py
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/14_dataclass/before.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/15_enums/after.py
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/15_enums/before.py
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/16_static/after.py
- Violation: Missing one-line docstring for 'place_a_guess' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'play' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/16_static/before.py
- Violation: Missing one-line docstring for 'place_a_guess' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'play' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/17_money/after.py
- Violation: Missing one-line docstring for 'order_food' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/17_money/before.py
- Violation: Missing one-line docstring for 'order_food' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/18_localvar/after.py
- Violation: Function 'place_a_guess' too long (11 > 10) (lines 10-20)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'play' too long (11 > 10) (lines 22-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'play' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'play' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/18_localvar/before.py
- Violation: Function 'place_a_guess' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'play' too long (11 > 10) (lines 23-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'play' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'play' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/19_mightyset/after.py
- Violation: Missing type hints on return type in 'main' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/19_mightyset/before.py
- Violation: Missing one-line docstring for 'detect_positive' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/20_mightydict/after.py
- Violation: Missing type hints on return type in 'add_customer' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/20_mightydict/before.py
- Violation: Missing type hints on return type in 'add_customer' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/21_f_strings/example.py
- Violation: Function 'main' too long (21 > 10) (lines 4-24)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/22_custom_exception/after.py
- Violation: Missing one-line docstring for 'take_holiday' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/23_mightytuple/after.py
- Violation: Function 'main' too long (15 > 10) (lines 12-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/23_mightytuple/before.py
- Violation: Function 'main' too long (19 > 10) (lines 12-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/24_set_dict_comp/after.py
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/24_set_dict_comp/before.py
- Violation: Function 'main' too long (12 > 10) (lines 4-15)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/25_dict_strategy/after.py
- Violation: Missing one-line docstring for 'main' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/25_dict_strategy/before.py
- Violation: Missing one-line docstring for 'should_buy' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/27_protocol_segregation/after.py
- Violation: Function 'main' too long (20 > 10) (lines 28-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/27_protocol_segregation/before.py
- Violation: Function 'main' too long (20 > 10) (lines 26-45)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/27_protocol_segregation/iot/service.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'register_device' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/quick_tips_shorts/28_func_composition/after.py
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/28_func_composition/before.py
- Violation: Missing type hints on return type in 'main' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/29_hungarian/after.py
- Violation: Missing one-line docstring for 'order_food' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/29_hungarian/before.py
- Violation: Missing one-line docstring for 'fn_order_food' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/30_small_exception_blocks/after.py
- Violation: Missing one-line docstring for 'read_int' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'place_a_guess' too long (11 > 10) (lines 13-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 26-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/30_small_exception_blocks/before.py
- Violation: Function 'place_a_guess' too long (15 > 10) (lines 5-19)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'place_a_guess' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (12 > 10) (lines 22-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/32_implicit_false/after.py
- Violation: Missing type hints on return type in 'process' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process_tickets' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/quick_tips_shorts/32_implicit_false/before.py
- Violation: Missing type hints on return type in 'process' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process_tickets' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/red_green_refactor/green/test_employee.py
- Violation: Missing type hints on return type in 'setUp' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_returns_a_float' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission_no_hours' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/red_green_refactor/red/test_employee.py
- Violation: Missing type hints on return type in 'setUp' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_returns_a_float' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission_no_hours' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/red_green_refactor/refactor/test_employee.py
- Violation: Missing type hints on return type in 'setUp' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_returns_a_float' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission_no_hours' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_with_commission' (line 35)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'test_employee_payout_commission_disabled' too long (11 > 10) (lines 44-54)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_commission_disabled' (line 44)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/red_green_refactor/refactor/testing_tips.py
- Violation: Function 'test_employee_attributes' too long (15 > 10) (lines 21-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_employee_attributes' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_returns_a_float' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_with_commission' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_with_commission' (line 48)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission_no_hours' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_no_commission' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_employee_payout_commission_disabled' (line 74)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'test_employee_payout_commission_disabled' (line 74)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/rest_vs_graphql/graphql/app.py
- Violation: Missing type hints on return type in 'graphql_playground' (line 12)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'graphql_server' too long (11 > 10) (lines 17-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'graphql_server' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'graphql_server' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/rest_vs_graphql/graphql/data.py
- Violation: Missing one-line docstring for 'update_blog' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/rest_vs_graphql/graphql/schema/author.py
- Violation: Missing type hints on params: _ in 'resolve_authors' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: _ in 'resolve_author' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/rest_vs_graphql/graphql/schema/blog.py
- Violation: Missing type hints on params: _ in 'resolve_blogs' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: _ in 'resolve_blog' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: _ in 'resolve_update_blog' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'resolve_blog_author' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/rest_vs_graphql/rest/app.py
- Violation: Missing type hints on return type in 'route_hello_world' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_all_blogs' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_get_blog' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_update_blog' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_all_authors' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'route_get_author' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/rest_vs_graphql/rest/data.py
- Violation: Missing one-line docstring for 'update_blog' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/slots/slots_class.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'get_set_delete' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/slots/slots_dataclass.py
- Violation: Missing type hints on return type in 'get_set_delete' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 42)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_parameters/before.py
- Violation: Function 'run' too long (11 > 10) (lines 56-66)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'main' too long (16 > 10) (lines 69-84)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 69)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/strategy_parameters/exchange.py
- Violation: Function 'get_market_data' too long (31 > 10) (lines 28-58)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/strategy_parameters/with_init_args.py
- Violation: Function 'run' too long (11 > 10) (lines 64-74)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (16 > 10) (lines 77-92)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 77)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/strategy_parameters/with_keyword_args.py
- Violation: Function 'run' too long (11 > 10) (lines 58-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 58)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (16 > 10) (lines 71-86)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 71)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/strategy_parameters/with_parameters_class.py
- Violation: Function 'run' too long (11 > 10) (lines 66-76)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run' (line 66)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (16 > 10) (lines 79-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'main' (line 79)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2022/strategy_pythonic/before/main.py
- Violation: Function 'main' too long (11 > 10) (lines 6-16)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/before/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (16 > 10) (lines 14-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/before/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/classic/main.py
- Violation: Function 'main' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/classic/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 36-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/classic/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/closure_example.py
- Violation: Missing type hints on return type in 'a' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Nested function 'b' detected (line 5)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'b' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/strategy_pythonic/dunder/main.py
- Violation: Function 'main' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/dunder/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 35-46)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/dunder/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function/main.py
- Violation: Function 'main' too long (12 > 10) (lines 17-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 29-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function2/main.py
- Violation: Function 'main' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function2/support/app.py
- Violation: Missing one-line docstring for 'random_strategy_generator' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'random_strategy' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in '__init__' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 36-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/function2/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/protocol/main.py
- Violation: Function 'main' too long (11 > 10) (lines 11-21)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/protocol/support/app.py
- Violation: Missing type hints on return type in '__init__' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'add_ticket' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'process_tickets' too long (12 > 10) (lines 44-55)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'process_tickets' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process_tickets' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/strategy_pythonic/protocol/support/ticket.py
- Violation: Missing type hints on return type in 'generate_id' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'process' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'process' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/structural_pattern_matching/example.py
- Violation: Missing one-line docstring for 'run_command_v1' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_command_v2' too long (14 > 10) (lines 22-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run_command_v2' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_command_v3' too long (14 > 10) (lines 38-51)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run_command_v3' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_command_v4' too long (14 > 10) (lines 62-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run_command_v4' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (11 > 10) (lines 78-88)
  - Minimal fix: Split into focused helpers; use early returns.
### 2022/testing_theory/testing_example.py
- Violation: Missing one-line docstring for 'add_three_alt' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'multiply_by_two' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/types/example.py
- Violation: Function 'luhn_checksum_with_doc' too long (23 > 10) (lines 4-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: number, return type in 'luhn_checksum_with_doc' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'luhn_checksum_with_doc' (line 4)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Nested function 'digits_of' detected (line 16)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on params: nr, return type in 'digits_of' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'luhn_checksum_with_type_hints' too long (12 > 10) (lines 29-40)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum_with_type_hints' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 30)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 43-54)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: number, return type in 'luhn_checksum' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 44)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on params: nr, return type in 'digits_of' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'main' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/types/type_driven_development.py
- Violation: Missing type hints on return type in 'is_eligible_for_bonus' (line 4)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/unit_testing/after/main.py
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/after/pay/payment.py
- Violation: Missing type hints on return type in 'pay_order' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pay_order' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/after/pay/processor.py
- Violation: Missing one-line docstring for 'charge' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 22-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 23)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'digits_of' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/unit_testing/after/pay/tests/test_payment.py
- Violation: Missing type hints on return type in 'test_pay_order' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_pay_order' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_pay_order_invalid' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_pay_order_invalid' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/after/pay/tests/test_processor.py
- Violation: Missing type hints on return type in 'test_card_number_valid_date' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_card_number_invalid_date' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_card_number_invalid_luhn' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_card_number_valid_luhn' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_charge_card_valid' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_charge_card_invalid' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/unit_testing/after_refactor/main.py
- Violation: Function 'main' too long (12 > 10) (lines 19-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/after_refactor/pay/processor.py
- Violation: Missing one-line docstring for 'charge' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 28-39)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 29)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'digits_of' (line 29)
  - Minimal fix: Annotate parameters and return type precisely.
### 2022/unit_testing/before/main.py
- Violation: Missing type hints on return type in 'main' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/before/pay/payment.py
- Violation: Missing type hints on return type in 'pay_order' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'pay_order' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2022/unit_testing/before/pay/processor.py
- Violation: Function 'luhn_checksum' too long (12 > 10) (lines 17-28)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'luhn_checksum' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'digits_of' detected (line 18)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'digits_of' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.

## Project: 2023

Standards consulted: /home/jon/Work/CODE_STANDARDS.md

### 2023/apitesting/main.py
- Violation: Missing type hints on return type in 'get_db' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_db' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'startup' (line 57)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'create_item' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_item' (line 79)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 91)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/apitesting/main_split.py
- Violation: Missing type hints on return type in 'get_db' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'get_db' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'startup' (line 35)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/apitesting/operations.py
- Violation: Missing one-line docstring for 'db_create_item' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'db_update_item' too long (11 > 10) (lines 60-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'db_update_item' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/apitesting/test_api.py
- Violation: Missing type hints on return type in 'override_get_db' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_create_item' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_create_item' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_read_item' too long (15 > 10) (lines 43-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_read_item' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_read_item' (line 43)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_update_item' too long (11 > 10) (lines 60-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'test_update_item' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_update_item' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'test_delete_item' (line 73)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'test_delete_item' (line 73)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/attrs/ecommerce_example_attrs.py
- Violation: Function 'main' too long (34 > 10) (lines 67-100)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 67)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/attrs/ecommerce_example_dataclass.py
- Violation: Missing one-line docstring for '__post_init__' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (34 > 10) (lines 57-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/attrs/ecommerce_example_pydantic.py
- Violation: Function 'main' too long (34 > 10) (lines 46-79)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/1_data_behavior.py
- Violation: Missing one-line docstring for 'get_bmi_category' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_email' too long (14 > 10) (lines 62-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_email' (line 62)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (32 > 10) (lines 78-109)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 78)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/2_properties.py
- Violation: Missing one-line docstring for 'bmi_category' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_email' too long (15 > 10) (lines 64-78)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_email' (line 64)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (33 > 10) (lines 81-113)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 81)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/3_dependency_injection.py
- Violation: Missing one-line docstring for 'bmi_category' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_email' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (40 > 10) (lines 78-117)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 78)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/4_email_function.py
- Violation: Missing one-line docstring for 'bmi_category' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_email' (line 69)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (37 > 10) (lines 78-114)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 78)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/5_encapsulation.py
- Violation: Missing type hints on return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/before.py
- Violation: Missing one-line docstring for 'get_bmi_category' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_email' too long (13 > 10) (lines 50-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_email' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (27 > 10) (lines 65-91)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/email_tools/service.py
- Violation: Function 'send_message' too long (11 > 10) (lines 13-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_message' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/email_tools/service_v2.py
- Violation: Missing one-line docstring for 'create_email_message' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'send_email' too long (14 > 10) (lines 14-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'send_email' (line 14)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/classguide/test_smoke.py
- Violation: Missing one-line docstring for 'test_examples_importable' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_func.py
- Violation: Missing one-line docstring for 'with_logging' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 9)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'benchmark' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 19)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_functools_wrap.py
- Violation: Missing one-line docstring for 'with_logging' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 11)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'benchmark' too long (11 > 10) (lines 20-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'benchmark' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 22)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_pass_obj.py
- Violation: Function 'with_logging' too long (12 > 10) (lines 11-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'with_logging' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'with_logging' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'decorator' detected (line 12)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'decorator' (line 12)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 14)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'benchmark' too long (11 > 10) (lines 25-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'benchmark' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 27)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_pass_obj_partial.py
- Violation: Missing one-line docstring for 'with_logging' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 13)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'benchmark' too long (11 > 10) (lines 22-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'benchmark' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 24)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'wrapper' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_pattern_call.py
- Violation: Missing one-line docstring for '__call__' (line 19)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'is_prime' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'count_prime_numbers' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/decorator/decorator_pattern_classic.py
- Violation: Missing one-line docstring for 'is_prime' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'execute' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'execute' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/doc/src/better_doc with_docstrings.py
- Violation: Missing type hints on params: initial_balance in '__init__' (line 26)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Multi-line docstring in 'deposit' (line 30)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'withdraw' too long (17 > 10) (lines 41-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'withdraw' (line 41)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'transfer' too long (22 > 10) (lines 59-80)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'transfer' (line 59)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function '_sufficient_balance' too long (15 > 10) (lines 82-96)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in '_sufficient_balance' (line 82)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'balance' (line 99)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Multi-line docstring in 'transaction_history' (line 110)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Missing one-line docstring for 'main' (line 122)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/doc/src/better_doc.py
- Violation: Missing type hints on params: initial_balance in '__init__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: amount in 'deposit' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: amount in 'withdraw' (line 31)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'withdraw' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: other, amount in 'transfer' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'transfer' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: amount in '_sufficient_balance' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/c1_after.py
- Violation: Nested function 'validator' detected (line 9)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/c1_before.py
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/c2_after.py
- Violation: Missing one-line docstring for 'create_payment' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/dunder/c2_before.py
- Violation: Missing type hints on params: cls, return type in '__new__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/dunder/c3_after.py
- Violation: Missing one-line docstring for 'main' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/c3_before.py
- Violation: Missing type hints on return type in '__repr__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/p2_emulate_custom_types.py
- Violation: Function 'main' too long (17 > 10) (lines 47-63)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/p3_operator_overloading.py
- Violation: Missing one-line docstring for 'main' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/dunder/p4_context_manager.py
- Violation: Missing type hints on params: host, username, password, return type in '__init__' (line 5)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__enter__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: exc_type, exc_val, exc_tb, return type in '__exit__' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/fastapi-router/api/__main__.py
- Violation: Missing one-line docstring for 'build_image' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_cloud_run_service' too long (22 > 10) (lines 29-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_cloud_run_service' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_noauth_iam_policy' too long (16 > 10) (lines 53-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_noauth_iam_policy' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (20 > 10) (lines 71-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 71)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/db/automation/run.py
- Violation: Function 'prepare_virtual_environment' too long (23 > 10) (lines 16-38)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'prepare_virtual_environment' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'run_automations' too long (29 > 10) (lines 41-69)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run_automations' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/db/automations.py
- Violation: Missing one-line docstring for 'create_db_automation' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_db_automation' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/db/core.py
- Violation: Missing one-line docstring for 'get_db' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/db/items.py
- Violation: Missing one-line docstring for 'create_db_item' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_db_item' too long (12 > 10) (lines 45-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_db_item' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/routers/automations.py
- Violation: Missing one-line docstring for 'read_automation' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'update_automation' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/api/routers/items.py
- Violation: Missing one-line docstring for 'read_item' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'read_item_automations' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update_item' too long (11 > 10) (lines 60-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update_item' (line 60)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 75)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi-router/code_runner/main.py
- Violation: Function 'run_code' too long (16 > 10) (lines 7-22)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'run_code' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'run_code' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi/2_creating_get_route_query.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 54-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 60)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/fastapi/3_more_routing.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 50-71)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 56)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_item' (line 75)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (20 > 10) (lines 84-103)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'update' (line 84)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 107)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi/4_validation_with_type_hints.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 54-75)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 54)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 60)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 60)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_item' (line 79)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (20 > 10) (lines 88-107)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 88)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 88)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 111)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi/5_validation_with_Query_and_Path.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 50-71)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 56)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_item' (line 75)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (20 > 10) (lines 86-105)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 86)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 86)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 109)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/fastapi/6_adding_openapi_documentation.py
- Violation: Function 'query_item_by_parameters' too long (22 > 10) (lines 63-84)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'query_item_by_parameters' (line 63)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'check_item' detected (line 69)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'check_item' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_item' (line 88)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'update' too long (38 > 10) (lines 105-142)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update' (line 105)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update' (line 105)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'delete_item' (line 146)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funclass/src/classes.py
- Violation: Missing one-line docstring for 'transfer' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (16 > 10) (lines 55-70)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 55)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funclass/src/functions.py
- Violation: Function 'cumulative_count' too long (14 > 10) (lines 13-26)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'cumulative_count' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'show_frequencies' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/observer_fn.py
- Violation: Missing type hints on return type in 'notify' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/funcpatterns/observer_oo.py
- Violation: Missing type hints on return type in 'attach' (line 24)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'detach' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'notify' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/strategy_fn.py
- Violation: Missing one-line docstring for 'bubble_sort' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort' too long (14 > 10) (lines 16-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'context' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/strategy_fn_partial.py
- Violation: Missing one-line docstring for 'bubble_sort' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'quick_sort' too long (14 > 10) (lines 17-30)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'quick_sort' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'context' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/strategy_oo.py
- Violation: Missing one-line docstring for 'sort' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'sort' too long (14 > 10) (lines 24-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'sort' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in '__init__' (line 41)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_strategy' (line 44)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'execute' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/template_method_fn.py
- Violation: Function 'template_method' too long (13 > 10) (lines 17-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'template_method' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/template_method_fn_ret.py
- Violation: Function 'base_template_method' too long (17 > 10) (lines 17-33)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'base_template_method' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'base_template_method' (line 17)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'template_method' detected (line 21)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'template_method' too long (11 > 10) (lines 21-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'template_method' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/funcpatterns/template_method_oo.py
- Violation: Missing one-line docstring for 'template_method' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/after.py
- Violation: Missing type hints on return type in '__init__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (19 > 10) (lines 26-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 26)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/before.py
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (19 > 10) (lines 29-47)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 29)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/constrained.py
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/upper_bound_after.py
- Violation: Function 'main' too long (15 > 10) (lines 42-56)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 42)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/generic/upper_bound_before.py
- Violation: Function 'main' too long (15 > 10) (lines 47-61)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 47)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/gildedrose/after/gilded_rose.py
- Violation: Missing one-line docstring for 'update_quality' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'update_quality_single' (line 84)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_quality_single' (line 84)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/gildedrose/after/tests/test_aged_brie.py
- Violation: Missing type hints on return type in 'test_aged_brie_increases_quality' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/after/tests/test_backstage.py
- Violation: Missing type hints on return type in 'test_backstage_passes_increase_quality' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_backstage_passes_increase_quality_by_2_when_sell_in_is_10_or_less' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_backstage_passes_increase_quality_by_3_when_sell_in_is_5_or_less' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_backstage_passes_quality_is_0_when_sell_in_is_0' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/after/tests/test_conjured.py
- Violation: Missing type hints on return type in 'test_conjured_degrades_twice_as_fast' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/after/tests/test_general.py
- Violation: Missing type hints on return type in 'test_item_doesnt_change_name' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_sell_in_decreases' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_quality_decreases' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_quality_is_never_negative' (line 28)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_quality_is_never_more_than_50' (line 34)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_quality_degrades_twice_as_fast_after_sell_in' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/after/tests/test_sulfuras.py
- Violation: Missing type hints on return type in 'test_item_sulfuras_sell_in_doesnt_decrease' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'test_item_sulfuras_quality_doesnt_decrease' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/gildedrose/before/gilded_rose.py
- Violation: Function 'update_quality' too long (29 > 10) (lines 6-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'update_quality' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_quality' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/gildedrose/before/tests/test_general.py
- Violation: Missing type hints on return type in 'test_fixme' (line 8)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/01-creator_after.py
- Violation: Missing type hints on return type in 'add_line_item' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/01-creator_before.py
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/02-information_expert_after.py
- Violation: Function 'main' too long (15 > 10) (lines 35-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 35)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/02-information_expert_before.py
- Violation: Missing one-line docstring for 'main' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/03-controller_after.py
- Violation: Missing type hints on return type in '__str__' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__repr__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (30 > 10) (lines 57-86)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_product' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 95)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_products_list' (line 99)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'bind_add_product' (line 107)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_del_product' (line 110)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 115)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'add_product' (line 122)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_product' (line 122)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'delete_product' (line 129)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/03-controller_before.py
- Violation: Missing type hints on return type in '__str__' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__repr__' (line 22)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (32 > 10) (lines 56-87)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 56)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'add_product' (line 89)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_product' (line 89)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'delete_product' (line 96)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_select_product' (line 104)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 107)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_products_list' (line 111)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/04-protected_variation_after.py
- Violation: Missing type hints on return type in '__str__' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__repr__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_add_product' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_del_product' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'update_products_list' (line 53)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (30 > 10) (lines 65-94)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_product' (line 100)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 103)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_products_list' (line 107)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'bind_add_product' (line 115)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_del_product' (line 118)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 123)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'add_product' (line 130)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_product' (line 130)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'delete_product' (line 137)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/04-protected_variation_before.py
- Violation: Missing type hints on return type in '__str__' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__repr__' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 49)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'create_ui' too long (30 > 10) (lines 57-86)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'create_ui' (line 57)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event in 'on_select_product' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: event in 'on_focus_out' (line 95)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'update_products_list' (line 99)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'bind_add_product' (line 107)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'bind_del_product' (line 110)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for '__init__' (line 115)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'add_product' (line 122)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'add_product' (line 122)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: event, return type in 'delete_product' (line 129)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/05-indirection_after.py
- Violation: Missing type hints on return type in 'get_discount' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (11 > 10) (lines 50-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 50)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/05-indirection_before.py
- Violation: Missing one-line docstring for 'main' (line 44)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/06-low_coupling_after.py
- Violation: Function 'main' too long (20 > 10) (lines 77-96)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 77)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/06-low_coupling_before.py
- Violation: Function 'main' too long (20 > 10) (lines 65-84)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 65)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/07-high_cohesion_after.py
- Violation: Missing type hints on return type in 'print' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__post_init__' (line 49)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'generate_vehicle_license' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'register_vehicle' (line 74)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/grasp/07-high_cohesion_before.py
- Violation: Function 'register_vehicle' too long (26 > 10) (lines 30-55)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'register_vehicle' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/08-polymorphism_after.py
- Violation: Missing type hints on return type in 'apply_conversion' (line 37)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'apply_conversion' (line 46)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (11 > 10) (lines 52-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/08-polymorphism_before.py
- Violation: Function 'convert' too long (13 > 10) (lines 19-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'convert' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (11 > 10) (lines 34-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/09-pure_fabrication_after.py
- Violation: Function 'main' too long (12 > 10) (lines 51-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 51)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/grasp/09-pure_fabrication_before.py
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/aiohttp_example.py
- Violation: Function 'main' too long (20 > 10) (lines 31-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/http2test.py
- Violation: Missing type hints on return type in 'fetch' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'fetch_multiple' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'measure_time' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 24)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/httpx_client_example.py
- Violation: Function 'main' too long (20 > 10) (lines 31-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/httpx_example.py
- Violation: Function 'main' too long (19 > 10) (lines 31-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/httpx_example_async.py
- Violation: Missing type hints on return type in 'fetch_post' (line 15)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'fetch_put' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'fetch_delete' (line 27)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (19 > 10) (lines 32-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'main' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/requests_example.py
- Violation: Function 'main' too long (19 > 10) (lines 31-49)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/httpx/requests_session_example.py
- Violation: Function 'main' too long (20 > 10) (lines 31-50)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/langchain/api_chain.py
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/langchain/main.py
- Violation: Function 'main' too long (27 > 10) (lines 36-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 36)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/logging/logging_formatting.py
- Violation: Function 'main' too long (13 > 10) (lines 5-17)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/logging/logging_papertrail.py
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/logging/logging_to_console.py
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/logging/logging_to_file.py
- Violation: Function 'main' too long (14 > 10) (lines 5-18)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/mbtesting/order_error.py
- Violation: Missing one-line docstring for 'update_li_quantity' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/mbtesting/test_order.py
- Violation: Missing one-line docstring for 'test_order' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'test_remove_line_item' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'test_update_li_quantity' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/monad/endofunctor.py
- Violation: Missing type hints on return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'map' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'map' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/monad/functor.py
- Violation: Function 'main' too long (14 > 10) (lines 21-34)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/monad/maybe_railroad.py
- Violation: Function 'main' too long (17 > 10) (lines 41-57)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 41)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/monad/maybe_railroad_v2.py
- Violation: Missing one-line docstring for 'maybe' (line 21)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'wrapper' detected (line 22)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Function 'main' too long (17 > 10) (lines 52-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 52)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/monad/monad.py
- Violation: Function 'main' too long (17 > 10) (lines 28-44)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/money/money.py
- Violation: Missing type hints on params: cls in 'mint' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (21 > 10) (lines 32-52)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/money/money_numpy.py
- Violation: Missing type hints on params: cls in 'mint' (line 16)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'main' too long (21 > 10) (lines 33-53)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 33)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/money/perform.py
- Violation: Missing one-line docstring for 'test_large_float' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (16 > 10) (lines 48-63)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 48)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/money/precision.py
- Violation: Function 'main' too long (21 > 10) (lines 9-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 9)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/openai/app.py
- Violation: Missing one-line docstring for 'display_widgets' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'extract_code' (line 30)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'choose_voice' (line 38)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'choose_voice' (line 38)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (34 > 10) (lines 46-79)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/openai/explainer.py
- Violation: Missing one-line docstring for 'send_question' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/openai/text_to_speech.py
- Violation: Function 'convert_text_to_mp3' too long (30 > 10) (lines 31-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'convert_text_to_mp3' (line 31)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/orm.py
- Violation: Missing one-line docstring for '__repr__' (line 32)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for '__repr__' (line 53)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (23 > 10) (lines 61-83)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 61)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/raw_sql.py
- Violation: Function 'main' too long (23 > 10) (lines 5-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/raw_sql_file.py
- Violation: Function 'main' too long (15 > 10) (lines 11-25)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 11)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/raw_sql_placeholders.py
- Violation: Function 'main' too long (25 > 10) (lines 5-29)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 5)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/orm/sql_query_builer.py
- Violation: Function 'main' too long (29 > 10) (lines 7-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 7)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/package/app/idgenerator/src/idgenerator.py
- Violation: Function 'generate_password' too long (22 > 10) (lines 10-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'generate_password' (line 10)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'generate_object_id' too long (12 > 10) (lines 63-74)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'generate_object_id' (line 63)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2023/package/app/idgenerator/src/utils.py
- Violation: Missing one-line docstring for 'luhn_checksum' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/package/app/idgenerator/test/test_idgenerator.py
- Violation: Missing one-line docstring for 'test_generate_password' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_generate_guid' too long (11 > 10) (lines 25-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'test_generate_guid' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandas/categorical_type.py
- Violation: Function 'main' too long (27 > 10) (lines 39-65)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 39)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandas/general_pandas_types.py
- Violation: Function 'main' too long (39 > 10) (lines 22-60)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 22)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandas/pandera_validation.py
- Violation: Function 'main' too long (46 > 10) (lines 23-68)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 23)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandera/pa_validation_decorator.py
- Violation: Missing one-line docstring for 'main' (line 16)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandera/pa_validation_schema_inference.py
- Violation: Function 'main' too long (15 > 10) (lines 13-27)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/pandera/pa_validation_type_hints.py
- Violation: Missing one-line docstring for 'main' (line 28)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/poetry/app/idgenerator_test/src/idgenerator.py
- Violation: Function 'generate_password' too long (22 > 10) (lines 10-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'generate_password' (line 10)
  - Minimal fix: Condense to a one-liner unless complex public API.
- Violation: Function 'generate_object_id' too long (12 > 10) (lines 63-74)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Multi-line docstring in 'generate_object_id' (line 63)
  - Minimal fix: Condense to a one-liner unless complex public API.
### 2023/poetry/app/idgenerator_test/src/utils.py
- Violation: Missing one-line docstring for 'luhn_checksum' (line 8)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/poetry/app/idgenerator_test/test/test_idgenerator.py
- Violation: Missing one-line docstring for 'test_generate_password' (line 15)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'test_generate_guid' too long (11 > 10) (lines 25-35)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'test_generate_guid' (line 25)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/rust/python/iot.py
- Violation: Missing type hints on return type in '__init__' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'status' (line 13)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'status' (line 13)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: name, ip, port, return type in 'connect' (line 20)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: message, return type in 'send' (line 30)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'receive' (line 33)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: name, ip, port, return type in 'connect' (line 39)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 43)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: message, return type in 'send' (line 47)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'receive' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: connection, return type in '__init__' (line 56)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: name, ip, port, return type in 'connect' (line 59)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'disconnect' (line 62)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: message, return type in 'send' (line 65)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'receive' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/rust/python/user.py
- Violation: Missing type hints on params: name, age, return type in '__init__' (line 6)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: message, return type in 'send_email' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/shellroast/after/src/main.py
- Violation: Function 'process_hash' too long (11 > 10) (lines 68-78)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_hash' (line 68)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'process_decode' too long (11 > 10) (lines 81-91)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_decode' (line 81)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'process_encode' too long (11 > 10) (lines 94-104)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'process_encode' (line 94)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 107)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/shellroast/after/src/shell/core.py
- Violation: Function 'parse_command_string' too long (13 > 10) (lines 20-32)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'parse_command_string' (line 20)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/shellroast/before/src/UtilPackage/EncodingApi.py
- Violation: Function 'EncodingManager' too long (18 > 10) (lines 6-23)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'EncodingManager' (line 6)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'Func_' detected (line 10)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'Func_' (line 10)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'Func_' (line 10)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Nested function 'Func_' detected (line 19)
  - Minimal fix: Lift helper to module level; keep functions small.
- Violation: Missing type hints on return type in 'Func_' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/shellroast/before/src/UtilPackage/HashingApi.py
- Violation: Missing one-line docstring for 'Hasher' (line 4)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/shellroast/before/src/UtilPackage/Shell.py
- Violation: Missing type hints on return type in '__repr__' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'getArgStr' (line 14)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__str__' (line 17)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'shellInput' too long (14 > 10) (lines 24-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Function 'parseCmd' too long (12 > 10) (lines 39-50)
  - Minimal fix: Split into focused helpers; use early returns.
### 2023/shellroast/before/src/UtilPackage/UtilFuncs.py
- Violation: Missing type hints on return type in 'TestFunction' (line 18)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/shellroast/before/src/main.py
- Violation: Function '__init__' too long (17 > 10) (lines 46-62)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for '__init__' (line 46)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'hashDoc' (line 64)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'DeDoc' (line 68)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'EnDoc' (line 72)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'Encode' too long (15 > 10) (lines 76-90)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: Text, EncoderName, return type in 'Encode' (line 76)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'Encode' (line 76)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'Decode' too long (15 > 10) (lines 92-106)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on params: Text, DecoderName, return type in 'Decode' (line 92)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'Decode' (line 92)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on params: Text, HasherName, return type in 'hashVal' (line 108)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'hashVal' (line 108)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'showFuncs' (line 119)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on params: Text, return type in 'SetText' (line 124)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Function 'Help' too long (11 > 10) (lines 133-143)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing type hints on return type in 'Help' (line 133)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'Help' (line 133)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'execute' too long (12 > 10) (lines 145-156)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'run' (line 158)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing type hints on return type in 'main' (line 170)
  - Minimal fix: Annotate parameters and return type precisely.
### 2023/state/classic.py
- Violation: Missing type hints on return type in 'edit' (line 7)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 9)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 11)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 19)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 21)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 23)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'show_content' (line 25)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 32)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 36)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 40)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 48)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 51)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 54)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 63)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 66)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 69)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in '__init__' (line 74)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'set_state' (line 78)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'edit' (line 81)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'review' (line 84)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'finalize' (line 87)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing type hints on return type in 'show_content' (line 90)
  - Minimal fix: Annotate parameters and return type precisely.
- Violation: Missing one-line docstring for 'main' (line 94)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/strict/1_after.py
- Violation: Function 'generate_breadcrumbs' too long (11 > 10) (lines 27-37)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_breadcrumbs' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (20 > 10) (lines 40-59)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 40)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/strict/1_before.py
- Violation: Function 'generate_breadcrumbs' too long (16 > 10) (lines 27-42)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'generate_breadcrumbs' (line 27)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Function 'main' too long (20 > 10) (lines 45-64)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'main' (line 45)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/strict/2_after.py
- Violation: Missing one-line docstring for 'to_uri' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
### 2023/strict/2_before.py
- Violation: Function 'to_uri' too long (14 > 10) (lines 18-31)
  - Minimal fix: Split into focused helpers; use early returns.
- Violation: Missing one-line docstring for 'to_uri' (line 18)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
- Violation: Missing one-line docstring for 'main' (line 34)
  - Minimal fix: Add a concise one-line docstring describing behaviour.
