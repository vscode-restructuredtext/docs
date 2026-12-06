.. meta::
   :description: reStructuredText linters and formatters.

Linters and Formatters
======================

.. list-table::
   :header-rows: 1

   * - Tool
     - What it checks
   * - `rstcheck <https://github.com/rstcheck/rstcheck>`_
     - RST syntax, and the syntax of code blocks
   * - `doc8 <https://github.com/PyCQA/doc8>`_
     - Style: line length, trailing whitespace, plus basic validity
   * - `restructuredtext-lint
       <https://github.com/twolfson/restructuredtext-lint>`_
     - Docutils errors and warnings
   * - `sphinx-lint <https://github.com/sphinx-contrib/sphinx-lint>`_
     - Common mistakes in Sphinx sources
   * - `rstformat <https://pypi.org/project/rstformat/>`_
     - Formats RST files

For a Sphinx project, a build with ``sphinx-build -W`` is the most complete
check, because it knows your extensions. Standalone linters may report Sphinx
directives and roles as unknown.

In VS Code, see :doc:`/articles/linter`.
