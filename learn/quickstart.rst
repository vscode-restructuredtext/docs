.. meta::
   :description: Write and convert your first reStructuredText document.

Quickstart
==========

This page takes about five minutes.

Install Docutils
----------------

With Python installed, create a virtual environment and install Docutils:

.. code-block:: bash

   python -m venv .venv
   . .venv/bin/activate
   pip install docutils

On Windows, activate with ``.venv\Scripts\activate``.

Write a document
----------------

Save the following as ``hello.rst``:

.. code-block:: rst

   Hello
   =====

   This is my **first** document.

   Things to try
   -------------

   #. Edit this file.
   #. Convert it again.

Convert it
----------

.. code-block:: bash

   docutils hello.rst hello.html

Open ``hello.html`` in a browser.

Three rules to remember
-----------------------

#. Separate blocks (paragraphs, lists, directives) with a blank line.
#. Indentation is meaningful. Content that belongs to something is indented
   under it, consistently.
#. A title underline must be at least as long as the title.

Continue with the :doc:`tutorial`, or keep the :doc:`/reference/cheatsheet`
open while you write.
