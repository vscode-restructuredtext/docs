.. meta::
   :description: Esbonio, the language server for Sphinx projects.

Esbonio
========

`Esbonio <https://github.com/swyddfa/esbonio>`_ is a language server for Sphinx
projects, created by Alex Carney. It works with reStructuredText and MyST
files.

Features
--------

* Completion suggestions
* Diagnostics from Sphinx builds
* Go to definition and go to implementation
* Document links, hover, and document and workspace symbols
* Live HTML preview with synchronized scrolling in VS Code

Use it in VS Code
-----------------

Install the `Esbonio extension
<https://marketplace.visualstudio.com/items?itemName=swyddfa.esbonio>`_. The
language server is bundled with it, but it needs access to the Python
environment that builds your documentation. Follow the `getting started guide
<https://docs.esbon.io/en/release/usage/getting-started.html>`_.

Esbonio runs your Sphinx build, including ``conf.py``, so only open projects
you trust.

Use it in other editors
-----------------------

Any editor with Language Server Protocol support can use it. See `editor
integrations
<https://docs.esbon.io/en/release/integrating/getting-started.html>`_.
