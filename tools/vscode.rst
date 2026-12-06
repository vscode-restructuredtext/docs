.. meta::
   :description: Edit reStructuredText in Visual Studio Code.

reStructuredText in VS Code
===========================

The `reStructuredText extension
<https://marketplace.visualstudio.com/items?itemName=lextudio.restructuredtext>`_
by LeXtudio Inc. provides snippets, editing helpers, formatting and linting,
and recommends the other extensions that complete the experience:

* `Syntax highlighting
  <https://marketplace.visualstudio.com/items?itemName=trond-snekvik.simple-rst>`_
  by Trond Snekvik
* IntelliSense and live preview from :doc:`Esbonio <esbonio>`

.. image:: /_static/main.gif
   :alt: Editing reStructuredText in Visual Studio Code

Install
-------

#. Upgrade to Visual Studio Code 1.82.0 or above.
#. Open the Extensions view.
#. Search for "restructuredtext".
#. Install the "reStructuredText" extension by LeXtudio.

To try new features early, install the pre-release version in VS Code Insiders.

Linting and formatting on desktop require Python 3.11 or above. Since release
190.4.14 they also work in VS Code for the Web through a bundled Python runtime.

Reference
---------

* :doc:`/articles/prerequisites`
* :doc:`/articles/configuration`
* :doc:`/articles/shortcuts`
* :doc:`/articles/troubleshooting`
* `Frequently asked questions
  <https://github.com/vscode-restructuredtext/vscode-restructuredtext/issues?q=is%3Aissue+label%3A%22faq+candidate%22+>`_

License and acknowledgements
----------------------------

The extension is licensed under the MIT License. See
:doc:`/articles/thirdparties` for third-party files included with releases.

* The logo comes from `Legendora Icon
  <http://raindropmemory.deviantart.com/art/Legendora-Icon-Set-118999011>`_ by
  `Teekatas Suwannakrua <http://raindropmemory.deviantart.com/>`__.
* Linter support is based on `Cody Hoover's ruby-linter
  <https://marketplace.visualstudio.com/items?itemName=hoovercj.ruby-linter>`_.
* The initial preview idea came from `Thomas Haakon Townsend's previewer
  <https://marketplace.visualstudio.com/items?itemName=tht13.rst-vscode>`_.
* IntelliSense is provided by :doc:`Esbonio <esbonio>`.
