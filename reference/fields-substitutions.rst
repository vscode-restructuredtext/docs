.. meta::
   :description: reStructuredText metadata fields, substitutions and includes.

Fields and Substitutions
========================

Document metadata
-----------------

A field list at the very top of a file is treated as metadata:

.. code-block:: rst

   :Author: A. Writer
   :Version: 1.0

   Title
   =====

Sphinx reads some fields specially, for example ``:orphan:`` for a page that is
intentionally not in any toctree.

Substitutions
-------------

Define text or an image once and reuse it:

.. rst-example::

   |product| supports |product| files.

   .. |product| replace:: Tidy Notes

``replace``, ``image``, ``unicode`` and ``date`` can be used in a substitution
definition. In Sphinx, set ``rst_prolog`` or ``rst_epilog`` in ``conf.py`` to
share definitions between all pages.

Including files
---------------

.. code-block:: rst

   .. include:: shared/notice.txt

Use a suffix other than ``.rst`` for included fragments, so that Sphinx does
not also build them as pages.
