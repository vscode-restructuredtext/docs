Linter
======

By `Lex Li`_

This article shows how the linter works.

Overview
--------
This extension can detect and launch various linters in the background to scan
the source files and report back common issues under ``PROBLEMS`` tab (which
can be opened via ``View | Problems`` menu item).

.. note:: As many linting rules are also available in Esbonio, you don't need
   to install a specific linter if you don't need its specific features.

.. note:: In Visual Studio Code for the Web, the supported linters and their
   Python dependencies are bundled with this extension. No installation is
   needed, and executable path settings are ignored.

Settings
--------
All linter settings are described in :doc:`/articles/configuration`. To compare
linting tools in general, see :doc:`/tools/linters`.

Supported Linters
-----------------
Three linters are currently supported,

rst-lint
::::::::
This linter provides essential rules. To install it,

.. code-block:: bash

   pip install restructuredtext_lint

doc8
::::
This linter provides enhanced rules. To install it,

.. code-block:: bash

   pip install doc8

.. note:: doc8 supersedes rst-lint, so rst-lint is disabled if doc8 is enabled.

rstcheck
::::::::
This linter provides enhanced rules. To install it,

.. code-block:: bash

   pip install rstcheck

.. note:: When an unsupported version is detected, this extension suggests the
   corresponding upgrade command. To disable those recommendations, set
   ``restructuredtext.linter.installRecommendation.disabled`` to ``true``.

Related Resources
-----------------

- :doc:`/articles/prerequisites`
- :doc:`/articles/shortcuts`
- :doc:`/articles/troubleshooting`
