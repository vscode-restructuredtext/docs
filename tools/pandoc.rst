Converting with Pandoc
======================

`Pandoc <https://pandoc.org/>`_ converts between many document formats.

.. code-block:: bash

   pandoc notes.md -t rst -o notes.rst
   pandoc guide.rst -o guide.docx

Pandoc understands standard reStructuredText, but not most Sphinx directives
and roles, so review converted Sphinx content carefully.
