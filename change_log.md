---
Time: 2025-11-12T02:32:24+11:00
Action: Normalize literal "\n" sequences and count violations
Commands:
- python script replaced literal "\n" text with real newlines in code_review.md
- python script produced counts of all violation keys
Summary:
- 754 Violation: Missing one-line docstring for 'main'
- 462 Violation: Function 'main' too long
- 248 Violation: Missing type hints on return type in 'main'
- 206 Violation: Missing type hints on return type in '__init__'
- 188 Violation: Missing one-line docstring for '__init__'
- 126 Violation: Missing 'from __future__ import annotations' at module top
- 74 Violation: Missing type hints on return type in 'update'
- 68 Violation: Missing type hints on return type in 'do_export'
- 56 Violation: Import not at top of file
- 54 Violation: Function '__init__' too long
