.. meta::
   :description: Which reStructuredText features need Sphinx.

Docutils or Sphinx?
===================

Many "RST errors" come from using Sphinx features in a place that only runs
Docutils, such as a README shown on PyPI.

.. list-table::
   :header-rows: 1

   * - Feature
     - Docutils
     - Sphinx
   * - Sections, lists, tables, links, footnotes
     - Yes
     - Yes
   * - ``image``, ``list-table``, admonitions, ``math``
     - Yes
     - Yes
   * - ``code``
     - Yes
     - Yes
   * - ``code-block``
     - Yes, with fewer options
     - Yes
   * - ``toctree``, ``literalinclude`` options such as ``:pyobject:``
     - No
     - Yes
   * - ``:ref:``, ``:doc:``, ``:download:``
     - No
     - Yes
   * - Domains such as ``:py:func:``
     - No
     - Yes
   * - ``versionadded``, ``seealso``, ``glossary``
     - No
     - Yes

If a file must render outside Sphinx, check it with ``rstcheck`` or build it
with ``docutils`` before publishing. See :doc:`/tools/linters`.
