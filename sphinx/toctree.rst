.. meta::
   :description: Organize Sphinx pages with the toctree directive.

Organizing Pages with toctree
=============================

The ``toctree`` directive connects documents into a hierarchy and drives the
navigation sidebar.

.. code-block:: rst

   .. toctree::
      :maxdepth: 2
      :caption: User Guide

      install
      usage
      Changelog <changes>

Entries are document names without the file suffix, relative to the current
file.

Useful options
--------------

``:maxdepth:``
   How many heading levels to show.

``:titlesonly:``
   Show only page titles.

``:hidden:``
   Build the navigation without printing a list on the page.

``:glob:``
   Allow wildcards such as ``api/*``.

The hierarchy does not affect URLs: a page's address comes from its file path.
You can regroup navigation without breaking links, but renaming or moving a file
changes its URL.
