"""Run the notebook in place, with static copies of its charts, and export the figures of the README."""

import base64
import os
from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "genetic_algorithm.ipynb"
FIGURES = ROOT / "docs" / "figures"

# GitHub cannot run the interactive charts, so each one is stored as a PNG too.
os.environ["PLOTLY_RENDERER"] = "plotly_mimetype+png"

notebook = nbformat.read(NOTEBOOK, as_version=4)
NotebookClient(notebook, resources={"metadata": {"path": ROOT}}, record_timing=False).execute()
nbformat.write(notebook, NOTEBOOK)

FIGURES.mkdir(parents=True, exist_ok=True)
for cell in notebook.cells:
    for output in cell.get("outputs", []):
        if image := output.get("data", {}).get("image/png"):
            path = FIGURES / f"{cell.id.removesuffix('-code')}.png"
            path.write_bytes(base64.b64decode(image))
            print(f"wrote {path.relative_to(ROOT)}")
