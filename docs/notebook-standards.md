# Notebook Standards

These standards keep notebooks consistent, useful, and reviewable.

## Required structure

Each notebook should include:

1. A clear title in the first markdown cell.
2. A short goal statement.
3. Reproducible setup code.
4. Small, understandable examples.
5. Notes on limitations or production considerations.

## Style

Use short explanations before code blocks. Keep cells focused. Avoid hiding important logic in large helper functions unless the notebook is specifically about that abstraction.

## Reproducibility

Prefer local sample data. Avoid hardcoded secrets, private endpoints, or API keys. When a third-party service is required, provide a local fallback where possible.

## Outputs

Do not commit large outputs, private data, credentials, or generated artifacts. Clear outputs before committing unless the output is intentionally small and useful for documentation.

## Review checklist

- The notebook runs from top to bottom.
- Dependencies are listed in `requirements.txt`.
- Sample data is included or clearly referenced.
- The learning objective is clear.
- Limitations are stated.
