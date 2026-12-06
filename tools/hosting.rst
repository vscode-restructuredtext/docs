Hosting
========

`Read the Docs <https://about.readthedocs.com/>`_ builds and hosts Sphinx
projects, with versioned documentation and pull request previews. Configure it
with a ``.readthedocs.yaml`` file in your repository:

.. code-block:: yaml

   version: 2
   build:
     os: ubuntu-24.04
     tools:
       python: "3.13"
   sphinx:
     configuration: docs/conf.py
   python:
     install:
       - requirements: docs/requirements.txt

Alternatives include GitHub Pages, GitLab Pages and any static web server. See
:doc:`/sphinx/publishing`.
