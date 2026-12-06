reStructuredText Guide
======================

This project provides the source for [www.restructuredtext.net](https://www.restructuredtext.net/).

Published page addresses are linked from the VS Code extension and elsewhere.
Do not rename pages or headings without checking them:

```bash
uv run sphinx-build -W -b html . _build/html
uv run python _tools/check_legacy_links.py _build/html
```
