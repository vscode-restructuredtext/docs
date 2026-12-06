.. meta::
   :description: Document APIs with Sphinx domains and autodoc.

Domains and API Documentation
=============================

Domains
-------

A domain groups directives and roles for one language, for example Python, C,
C++ and JavaScript.

.. code-block:: rst

   .. py:function:: greet(name)

      Return a greeting for *name*.

   Call :py:func:`greet` to say hello.

autodoc
-------

``sphinx.ext.autodoc`` imports your Python modules and renders their
docstrings:

.. code-block:: python

   extensions = ["sphinx.ext.autodoc", "sphinx.ext.napoleon"]

.. code-block:: rst

   .. automodule:: mypackage.core
      :members:

The package must be importable when you build. ``napoleon`` adds support for
Google and NumPy style docstrings, and ``autosummary`` generates summary tables
and stub pages.

Importing a module runs its code, so only document code you trust.
