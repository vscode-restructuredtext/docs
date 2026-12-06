.. meta::
   :description: reStructuredText simple, grid, list and CSV tables.

Tables
======

Simple tables
-------------

.. rst-example::

   =====  =====
   Name   Value
   =====  =====
   one    1
   two    2
   =====  =====

Columns are fixed by the ``=`` borders. The first column cannot be empty.

Grid tables
-----------

.. rst-example::

   +--------+------------------------+
   | Name   | Notes                  |
   +========+========================+
   | one    | * Cells can hold lists |
   |        | * and several lines    |
   +--------+------------------------+
   | spans both columns              |
   +---------------------------------+

List tables
-----------

Easier to edit and friendlier to version control:

.. rst-example::

   .. list-table:: Settings
      :header-rows: 1

      * - Name
        - Default
      * - ``color``
        - ``auto``

CSV tables
----------

.. rst-example::

   .. csv-table::
      :header: "Name", "Value"

      "one", 1
      "two", 2

Use the ``:file:`` option to load the data from a CSV file.
