.. meta::
   :description: reStructuredText notes, warnings, footnotes, citations and comments.

Admonitions, Footnotes and Citations
====================================

Admonitions
-----------

Docutils defines ``attention``, ``caution``, ``danger``, ``error``, ``hint``,
``important``, ``note``, ``tip``, ``warning`` and the generic ``admonition``.

.. rst-example::

   .. note:: Short notes fit on one line.

   .. admonition:: A custom title

      The generic form takes a title as its argument.

Footnotes
---------

.. rst-example::

   Automatically numbered. [#]_ Named, so it can be reused. [#why]_

   .. [#] First footnote.
   .. [#why] Second footnote.

Citations
---------

.. rst-example::

   Described by Knuth. [Knuth84]_

   .. [Knuth84] D. Knuth, "Literate Programming", 1984.

Comments
--------

A line starting with ``..`` that is not a directive, target, footnote or
substitution is a comment, together with the indented lines below it:

.. code-block:: rst

   .. This does not appear in the output.
      Neither does this.
