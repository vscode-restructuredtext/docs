.. meta::
   :description: One-page reStructuredText cheat sheet.

Cheat Sheet
===========

.. code-block:: rst

   =============
   Page title
   =============

   Section
   =======

   Subsection
   ----------

   *emphasis*  **strong**  ``literal``

   * bullet item
   * another item

   #. numbered item
   #. another item

   term
      Definition of the term.

   `External link <https://example.com>`_

   .. _my-label:

   Linkable section
   ================

   See :ref:`my-label` and :doc:`other-page`.      (Sphinx only)

   Literal block follows::

      indented text, shown as is

   .. code-block:: python                           (Sphinx; "code" in Docutils)

      print("hello")

   .. image:: picture.png
      :alt: Description
      :width: 400px

   .. note:: Something worth noticing.

   A footnote reference. [#]_

   .. [#] The footnote text.

   |name| is replaced.

   .. |name| replace:: This substitution

   .. This line is a comment.
