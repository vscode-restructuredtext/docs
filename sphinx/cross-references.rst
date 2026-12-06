.. meta::
   :description: Sphinx cross-references with ref, doc and intersphinx.

Cross-References
================

Sphinx checks these references at build time.

Documents and labels
--------------------

.. code-block:: rst

   :doc:`usage`                     Link to a page, using its title
   :doc:`the guide </usage>`        Custom text; "/" is the source root

   .. _configure-proxy:

   Configuring a proxy
   -------------------

   :ref:`configure-proxy`           Uses the section title as link text

Labels are global to the project, so keep them unique. Prefer ``:ref:`` over
hard-coded URLs: it survives moving the section to another page.

Other targets
-------------

* ``:term:`` links to a ``glossary`` entry.
* ``:numref:`` references numbered figures and tables (enable ``numfig``).
* ``:download:`` copies a file into the output and links to it.

Other projects
--------------

With ``sphinx.ext.intersphinx`` you can link into other Sphinx sites:

.. code-block:: python

   extensions = ["sphinx.ext.intersphinx"]
   intersphinx_mapping = {"python": ("https://docs.python.org/3", None)}

.. code-block:: rst

   :py:class:`pathlib.Path`
