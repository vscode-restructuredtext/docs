.. meta::
   :description: reStructuredText paragraphs, emphasis, literals and escaping.

Paragraphs and Inline Markup
============================

Paragraphs are separated by blank lines.

.. rst-example::

   This is *emphasis*, this is **strong**, and this is ``literal text``.

   | Line blocks keep
   | their line breaks.

       An indented paragraph becomes a block quote.

Boundaries
----------

Inline markup must be separated from surrounding text by whitespace or
punctuation. To attach it to a word, escape the space with a backslash:

.. rst-example::

   One **file**\ s, many **line**\ s.

Escaping
--------

A backslash removes the special meaning of the next character:

.. rst-example::

   \*not emphasis\* and a trailing underscore\_

Inline markup cannot be nested.
