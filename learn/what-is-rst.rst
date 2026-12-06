.. meta::
   :description: What reStructuredText is, and how it relates to Docutils and Sphinx.

What is reStructuredText?
=========================

reStructuredText is a lightweight markup language. You write plain text with a
few conventions, and a processor turns it into a structured document that can
be published in several formats.

The pieces
----------

reStructuredText
   The markup syntax itself, defined by the
   `reStructuredText specification
   <https://docutils.sourceforge.io/docs/ref/rst/restructuredtext.html>`_.

Docutils
   The reference implementation, written in Python. It parses RST and writes
   HTML, LaTeX, XML, manual pages and more. See :doc:`/tools/docutils`.

Sphinx
   A documentation generator built on Docutils. It connects many RST files into
   one site and adds cross-references, indexes, API documentation and
   extensions. See :doc:`/sphinx/index`.

What makes it different
-----------------------

* **A defined specification.** There is one syntax, rather than many dialects.
* **Extensible by design.** :doc:`Directives and roles
  </reference/directives-roles>` add new block and inline constructs without
  changing the syntax.
* **Suited to large documents.** With Sphinx you get cross-references that are
  checked at build time.

The cost is that it is stricter than Markdown: indentation and blank lines
matter. :doc:`/reference/common-errors` covers the usual surprises.

Next step: :doc:`quickstart`.
