.. meta::
   :description: reStructuredText bullet, numbered, definition and field lists.

Lists
=====

Bullet and numbered lists
-------------------------

.. rst-example::

   * First item
   * Second item,
     continued on an aligned line

     * Nested item, after a blank line

   1. Explicit number
   2. Next number

   #. Automatic number
   #. Another one

Definition lists
----------------

.. rst-example::

   term
      The definition is indented, with no blank line after the term.

   another term
      Another definition.

Field lists
-----------

.. rst-example::

   :Author: A. Writer
   :Status: Draft

Option lists
------------

.. rst-example::

   -v           Verbose output.
   --file=FILE  Input file.
