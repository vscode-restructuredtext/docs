.. meta::
   :description: How reStructuredText directives and roles work.

Directives and Roles
====================

These are the two extension points of reStructuredText.

Directives
----------

A directive is a block with a name, optional arguments, options and content:

.. code-block:: rst

   .. name:: argument
      :option: value

      Content, indented, after a blank line.

Docutils ships directives such as ``image``, ``figure``, ``include``,
``contents``, ``math``, ``list-table``, ``csv-table``, ``raw`` and the
admonitions. See the `directive reference
<https://docutils.sourceforge.io/docs/ref/rst/directives.html>`_.

``include`` and ``raw`` can read files or inject output. Disable them when you
process untrusted input.

Roles
-----

A role applies to inline text:

.. rst-example::

   Water is H\ :sub:`2`\ O and the area is r\ :sup:`2`.

   Inline math: :math:`a^2 + b^2 = c^2`.

See the `role reference
<https://docutils.sourceforge.io/docs/ref/rst/roles.html>`_. Single backticks
without a role use the *default role*, which depends on the tool.

Adding your own
---------------

Sphinx extensions register new directives and roles in Python. See the
`Sphinx extension tutorials
<https://www.sphinx-doc.org/en/master/development/tutorials/index.html>`_.
