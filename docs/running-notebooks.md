# Running Notebooks

## Local setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

## Recommended workflow

Open notebooks from the repository root so relative paths resolve correctly. The sample notebooks expect paths such as `../../datasets/sample/text_examples.csv` from within notebook folders.

## Troubleshooting

If a notebook cannot find a dataset, confirm that you launched Jupyter from the repository root and that the `datasets/sample` folder is present.

If imports fail, reinstall dependencies with:

```bash
pip install -r requirements.txt
```
