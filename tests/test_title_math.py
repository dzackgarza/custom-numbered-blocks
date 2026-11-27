"""A block title given by the title attribute is read as Markdown.

Renders tests/title-math to HTML with Quarto and reads the block title. A title
written `title="... $r + a = 22$"` must reach the page as a math span that
MathJax typesets, not as the literal dollar-delimited text.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

PROJECT = Path(__file__).parent / "title-math"


def test_title_attribute_math_renders_as_math(tmp_path):
    project = tmp_path / "title-math"
    shutil.copytree(PROJECT, project, symlinks=False)
    subprocess.run(["uvx", "--from", "quarto-cli", "quarto", "render", "index.qmd", "--to", "html"],
                   cwd=project, check=True, capture_output=True, timeout=300)
    html = (project / "index.html").read_text()
    summary = html[html.index("<summary>"):]
    title = summary[:summary.index("</summary>")]
    assert "$r + a = 22$" not in title
    assert '<span class="math inline">\\(r + a = 22\\)</span>' in title
    assert "(W) is the coarsening half of the dichotomy" in html
    assert "1. A numbered title with <em>emphasis</em>" in html
