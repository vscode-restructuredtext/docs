.. meta::
   :description: Learn reStructuredText: tutorial, syntax reference, Sphinx guides and editor tools.

.. _index:

reStructuredText Guide
======================

reStructuredText (RST) is a plain text markup language that stays readable as
source and turns into HTML, PDF, ePub and other formats. It is the markup of
Docutils, the default markup of Sphinx, and is used by the Python
documentation, the Linux kernel documentation and many other projects.

.. rst-example::

   A paragraph with *emphasis*, **strong text** and ``literal text``.

   * Lists are written the way you would type them in an email.
   * Links look like this: `Docutils <https://docutils.sourceforge.io/>`_.

   .. tip:: Directives such as this one add richer content.

Where to start
--------------

* **New to reStructuredText:** :doc:`learn/what-is-rst`, then the
  :doc:`learn/quickstart`.
* **Looking up syntax:** the :doc:`reference/cheatsheet` and the
  :doc:`reference/index`.
* **Something renders wrong:** :doc:`reference/common-errors`.
* **Building a documentation site:** :doc:`sphinx/getting-started`.
* **Choosing tools and editors:** :doc:`tools/index`.

.. _getting-started:

Using the VS Code extension?
----------------------------

Install the `reStructuredText extension
<https://marketplace.visualstudio.com/items?itemName=lextudio.restructuredtext>`_
and see :doc:`tools/vscode`, or go straight to:

* :doc:`articles/prerequisites`
* :doc:`articles/configuration`
* :doc:`articles/troubleshooting`

.. raw:: html

   <span id="restructuredtext-ecosystem-in-visual-studio-code"></span>
   <span id="license"></span>
   <span id="acknowledgements"></span>
   <span id="logo"></span>
   <span id="linter"></span>
   <span id="live-preview"></span>
   <span id="intellisense"></span>

.. toctree::
   :hidden:

   learn/index
   reference/index
   sphinx/index
   tools/index
   VS Code Extension <articles/index>

.. toctree::
   :hidden:
   :caption: About

   articles/history
   articles/development
   articles/thirdparties
   privacy
   Visit Docs Home <https://docs.lextudio.com>
   Support Services <https://docs.lextudio.com/support>
