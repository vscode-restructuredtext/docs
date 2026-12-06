.. meta::
   :description: reStructuredText section titles and heading levels.

Sections and Document Structure
===============================

A section title is a line of text underlined, and optionally overlined, with a
repeated punctuation character.

.. code-block:: rst

   =====
   Title
   =====

   Chapter
   =======

   Section
   -------

   Subsection
   ~~~~~~~~~~

Rules
-----

* The underline must be at least as long as the title text.
* With an overline, it must match the underline.
* Levels are decided by the order styles first appear in the file. Overline plus
  underline is a different style from underline alone with the same character.
* Do not skip levels.

A common convention, used by the Python documentation, is ``#`` with overline
for parts, ``*`` with overline for chapters, then ``=``, ``-``, ``^`` and
``"``.

Transitions
-----------

A line of four or more punctuation characters, with blank lines around it,
draws a separator between parts of a section:

.. code-block:: rst

   First part.

   ----

   Second part.

Table of contents
-----------------

Docutils uses ``.. contents::`` for a table of contents within one page.
Sphinx links pages together with :doc:`toctree </sphinx/toctree>`.
