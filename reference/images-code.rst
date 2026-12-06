.. meta::
   :description: reStructuredText images, figures and code blocks.

Images and Code
===============

Images and figures
------------------

.. code-block:: rst

   .. image:: diagram.png
      :alt: Data flow
      :width: 60%
      :align: center

   .. figure:: diagram.png
      :alt: Data flow

      A figure is an image with a caption.

Always give ``:alt:`` text. Paths are relative to the current file; in Sphinx a
leading ``/`` means the source root.

Literal blocks
--------------

.. rst-example::

   End a paragraph with two colons::

      def f():
          return 1

The block ends when the indentation returns to the previous level.

Highlighted code
----------------

.. rst-example::

   .. code:: python

      print("hello")

Sphinx provides ``code-block`` with more options:

.. rst-example::

   .. code-block:: python
      :linenos:
      :emphasize-lines: 2
      :caption: example.py

      def f():
          return 1

To include code from a file, so it cannot go out of date:

.. code-block:: rst

   .. literalinclude:: ../example.py
      :language: python
      :lines: 1-10
