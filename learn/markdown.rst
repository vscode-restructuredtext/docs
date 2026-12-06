.. meta::
   :description: reStructuredText for Markdown users, with a side-by-side syntax table.

Coming from Markdown
====================

Syntax side by side
-------------------

.. list-table::
   :header-rows: 1
   :widths: 20 40 40

   * - Element
     - Markdown
     - reStructuredText
   * - Emphasis
     - ``*text*``
     - ``*text*``
   * - Strong
     - ``**text**``
     - ``**text**``
   * - Inline code
     - ```text```
     - ````text````
   * - Link
     - ``[label](url)``
     - ```label <url>`_``
   * - Heading
     - ``## Title``
     - Title with an underline
   * - Image
     - ``![alt](pic.png)``
     - ``.. image:: pic.png`` with ``:alt:``
   * - Code block
     - Triple backticks
     - ``::`` or ``.. code-block::``
   * - Comment
     - ``<!-- text -->``
     - ``.. text``

Habits to change
----------------

* Single backticks are *interpreted text*, not code. Use double backticks.
* Inline markup cannot be nested, for example bold text inside a link.
* Nested lists need a blank line and must align with the parent item's text.

Choosing between RST and MyST
-----------------------------

`MyST <https://myst-parser.readthedocs.io/>`_ is a Markdown flavour that
supports Sphinx directives and roles. A Sphinx project can mix ``.rst`` and
``.md`` files, so migration in either direction can be gradual. Prefer RST when
you follow a project that already uses it or need its full directive syntax
natively; prefer MyST when contributors mainly know Markdown.

Converting existing files
-------------------------

:doc:`Pandoc </tools/pandoc>` converts Markdown to RST. Review the output:
tables, nested markup and tool-specific extensions often need manual work.
