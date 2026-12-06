.. meta::
   :description: Create and build your first Sphinx project.

Getting Started with Sphinx
===========================

Install
-------

Inside a virtual environment:

.. code-block:: bash

   pip install sphinx

Create a project
----------------

.. code-block:: bash

   sphinx-quickstart docs

Answer the prompts. You get:

``conf.py``
   Project configuration, written in Python.

``index.rst``
   The root document.

``Makefile`` and ``make.bat``
   Build shortcuts.

Build
-----

.. code-block:: bash

   sphinx-build -b html docs docs/_build/html

Open ``docs/_build/html/index.html``. Add ``-W`` to turn warnings into errors,
which is useful in continuous integration.

Because ``conf.py`` and extensions are Python code, only build projects you
trust.

Next: :doc:`add more pages <toctree>`. The official `Sphinx tutorial
<https://www.sphinx-doc.org/en/master/tutorial/index.html>`_ goes further.
