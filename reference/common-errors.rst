.. meta::
   :description: Common reStructuredText errors and how to fix them.

Common Errors and Fixes
=======================

Title underline too short
-------------------------

.. code-block:: rst

   Installing
   =====

Make the underline at least as long as the title.

Unexpected indentation
----------------------

.. code-block:: rst

   A paragraph.
      An indented line.

Add a blank line if you meant a block quote, or remove the indentation.

Block ends without a blank line
-------------------------------

Messages such as "Bullet list ends without a blank line; unexpected unindent"
mean exactly that: add a blank line after the block.

Nested list shown as one paragraph
----------------------------------

.. code-block:: rst

   * Parent
     * Child

Put a blank line between the parent text and the child list.

Inline start-string without end-string
--------------------------------------

A ``*``, backtick or ``|`` opened markup that never closed. Close it, or escape
the character with a backslash, as in ``\*args``.

Markup shown literally
----------------------

``word**bold**`` does not work because markup needs a boundary before it. Write
``word\ **bold**``.

Unknown directive type or interpreted text role
-----------------------------------------------

Either the name is misspelled, the Sphinx extension that provides it is missing
from ``extensions`` in ``conf.py``, or you are using a Sphinx feature with plain
Docutils. See :doc:`docutils-vs-sphinx`.

Directive content ignored or reported as an argument
----------------------------------------------------

Options go directly under the directive line, then a blank line, then content,
all with the same indentation:

.. code-block:: rst

   .. code-block:: python
      :linenos:

      print("hello")

Duplicate explicit target name
------------------------------

Two named links use the same label for different addresses. Use anonymous links
ending in ``__``. See :doc:`links`.

Document isn't included in any toctree
--------------------------------------

Add the page to a :doc:`toctree </sphinx/toctree>`, or put ``:orphan:`` at the
top of the file.
