.. meta::
   :description: reStructuredText external links, targets and references.

Links and References
====================

External links
--------------

.. rst-example::

   `Python <https://www.python.org/>`_ as an inline link.

   A named link to Sphinx_, with the target defined separately.

   .. _Sphinx: https://www.sphinx-doc.org/

   Bare addresses such as https://example.com are linked automatically.

A single trailing underscore creates a named link. Two underscores create an
anonymous link, which avoids "duplicate target name" messages when several
links share the same label:

.. rst-example::

   `here <https://example.com/a>`__ and `here <https://example.com/b>`__

Links within a document
-----------------------

Section titles are targets automatically:

.. code-block:: rst

   See `External links`_.

You can also define an explicit label before any element:

.. code-block:: rst

   .. _install-steps:

   Installing
   ----------

   Follow the install-steps_.

Across documents
----------------

Plain Docutils processes one file at a time. For checked links between files,
use the Sphinx ``:ref:`` and ``:doc:`` roles described in
:doc:`/sphinx/cross-references`.
