# LLM Output Auditor

A lightweight Python automation tool that audits AI/LLM outputs against configurable quality rules and generates a structured JSON report.

## Features
- Validates required fields and non-empty values.
- Checks word count bounds (`min_words` and `max_words`).
- Detects forbidden or low-confidence phrases (case-insensitive).
- Optionally validates whether a response is valid JSON.
- Outputs summary pass/fail metrics and per-item issue details to `audit_report.json`.

## Project Structure
```text
llm-output-auditor/
├── audit.py
├── rules.json
├── data/
│   └── sample_outputs.json
├── .gitignore
└── README.md
```

## How to Run
Run the auditor against the sample dataset using Python standard library only:

```bash
python audit.py
```

To audit a custom JSON file:

```bash
python audit.py path/to/custom_outputs.json
```

## Limitations
- Rule-based checks verify formatting, length, required fields, and keyword rules; they do not replace deep semantic fact-checking or domain-specific evaluation.
- 
