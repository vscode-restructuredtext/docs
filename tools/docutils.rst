Docutils
========

`Docutils <https://docutils.sourceforge.io/>`_ is the reference implementation
of reStructuredText.

.. code-block:: bash

   pip install docutils
   docutils input.rst output.html

It also installs commands such as ``rst2html``, ``rst2latex``, ``rst2man`` and
``rst2xml``.

From Python:

.. code-block:: python

   from docutils.core import publish_string

   html = publish_string(
       "Hello *world*",
       writer_name="html",
       settings_overrides={
           "file_insertion_enabled": False,
           "raw_enabled": False,
       },
   )

Keep those two settings when the input is untrusted: they stop documents from
reading local files or injecting raw HTML.
