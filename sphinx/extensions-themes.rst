.. meta::
   :description: Popular Sphinx extensions and themes.

Extensions and Themes
=====================

Extensions
----------

Install the package, then list it in ``conf.py``:

.. code-block:: python

   extensions = [
       "sphinx.ext.intersphinx",
       "sphinx_copybutton",
   ]

Some widely used ones:

* `Built-in extensions
  <https://www.sphinx-doc.org/en/master/usage/extensions/index.html>`_ such as
  ``autodoc``, ``intersphinx`` and ``todo``
* `sphinx-copybutton <https://sphinx-copybutton.readthedocs.io/>`_
* `sphinx-design <https://sphinx-design.readthedocs.io/>`_ for grids, cards and
  tabs
* `MyST-Parser <https://myst-parser.readthedocs.io/>`_ for Markdown sources
* `sphinx-reredirects <https://documatt.com/sphinx-reredirects/>`_ to keep old
  page addresses working

Themes
------

Set ``html_theme`` in ``conf.py``:

.. code-block:: python

   html_theme = "furo"

Popular choices include `Furo <https://pradyunsg.me/furo/>`_,
`PyData <https://pydata-sphinx-theme.readthedocs.io/>`_,
`Read the Docs <https://sphinx-rtd-theme.readthedocs.io/>`_ and the built-in
``alabaster``. Browse more in the
`Sphinx themes gallery <https://sphinx-themes.org/>`_.
