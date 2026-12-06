.. meta::
   :description: Step-by-step reStructuredText tutorial.

Tutorial
========

Build up one document step by step: notes for an imaginary command-line tool.

Title and sections
------------------

.. code-block:: rst

   ==========
   Tidy Notes
   ==========

   Installing
   ==========

   Usage
   =====

   Options
   -------

RST has no fixed heading characters. The order in which adornment styles first
appear defines the levels. See :doc:`/reference/sections`.

Text and lists
--------------

.. rst-example::

   Tidy **renames** files by date. Run ``tidy --help`` for a summary.

   * It never deletes anything.
   * It can preview changes:

     #. Pass ``--dry-run``.
     #. Read the report.

Note the blank line before the nested list.

Commands
--------

.. rst-example::

   Install it with pip::

      pip install tidy

The ``::`` at the end of a paragraph starts a literal block. To choose the
highlighting language in Sphinx, use ``.. code-block::`` instead.

Options as a table
------------------

.. rst-example::

   =============  ==============================
   Option         Meaning
   =============  ==============================
   ``--dry-run``  Show changes without applying.
   ``--quiet``    Print errors only.
   =============  ==============================

Warnings and links
------------------

.. rst-example::

   .. warning:: Back up your files before the first run.

   Report problems on the `issue tracker`_.

   .. _issue tracker: https://example.com/issues

Where next
----------

Split the notes into several pages and publish them with
:doc:`Sphinx </sphinx/getting-started>`.
