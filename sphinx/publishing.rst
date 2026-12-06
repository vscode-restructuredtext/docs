.. meta::
   :description: Publish Sphinx documentation.

Publishing
==========

Sphinx writes static files, so any web host works.

* **Read the Docs** builds from your repository on each push. See
  :doc:`/tools/hosting`.
* **GitHub Pages or GitLab Pages:** build in CI and upload the HTML directory.
  Add ``sphinx.ext.githubpages`` for GitHub Pages.
* **PDF:** use the ``latexpdf`` target (requires LaTeX).

Before publishing
-----------------

.. code-block:: bash

   sphinx-build -W -b html docs docs/_build/html
   sphinx-build -b linkcheck docs docs/_build/linkcheck

Pin your documentation dependencies so that builds are reproducible, and keep
published addresses stable.
