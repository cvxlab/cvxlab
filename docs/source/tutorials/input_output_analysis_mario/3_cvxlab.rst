:tocdepth: 2

.. _ioa_mario_cvxlab_tutorial:

CVXlab model formulation and solution
=====================================

Implement the :doc:`modelling approach <1_approach>` in CVXlab using the
fictitious SUT in :download:`concept.xlsx <materials/concept.xlsx>`.
The supplied model inputs reproduce these reference values and the four
electricity scenarios. The :doc:`MARIO exercise <2_mario>` will use a separate
empirical dataset for Italy, with the reference period still to be selected.


From mathematical notation to CVXlab settings
---------------------------------------------

Related user guide step: :ref:`conceptual-model-definition`.

The :doc:`modelling approach <1_approach>` defines the economic relationships.
Three fundamental elements translate them into CVXlab settings:

- **Sets** define coordinates, filtered subgroups, and scenario instances.
- **Data Tables and Variables** organize the data and expose the matrices and
  vectors used in the mathematical formulation.
- **Problems and Expressions** group the equations that determine endogenous
  variables from exogenous inputs.

Sets
~~~~

Dimension sets define the rows and columns of Variables. Inter-problem sets
create separate problem instances: here, ``scenarios`` has
``split_problem: true``, so each symbolic problem has one instance per scenario.
The Sets are defined in ``structure_sets.yml``; their coordinates are supplied
in ``sets.xlsx``.

.. list-table:: Sets of the tutorial model
  :header-rows: 1
  :widths: 25 25 25 25

  * - Set name
    - Symbol
    - Cardinality
    - Set type
  * - products
    - :math:`c`
    - 3
    - Dimension set
  * - accounts
    - :math:`a`
    - 5
    - Dimension set
  * - region
    - :math:`r`
    - 2
    - Dimension set
  * - extensions
    - :math:`k`
    - 2
    - Dimension set
  * - scenarios
    - :math:`i`
    - 4
    - Inter-problem set

Dimension sets can be filtered to represent subgroups: filtering ``accounts``
by category isolates the four intermediate activities and the one final-demand
account. Aggregation maps can also be defined to visualize aggregated results.

Example 1: shared reference data from use_0
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A Data Table defines the coordinates and type of its data. Its Variables select
subsets and assign Sets to matrix rows and columns.

The exogenous Data Table ``use_0`` has ``coordinates: [products, accounts]``.
Two Variables are derived from it:

- ``U_0`` selects ``category: intermediate`` from ``accounts``. Assigning
  ``products`` to rows and ``accounts`` to columns gives a :math:`3\times4`
  domestic intermediate-use matrix.
- ``Y_0`` selects ``category: final`` from ``accounts``. With the same row and
  column assignments, it gives a :math:`3\times1` domestic final-demand matrix.

The Data Table does not include ``scenarios``. Consequently, ``U_0`` and ``Y_0``
are shared reference inputs: every scenario instance that uses them receives
the same values.

Example 2: scenario results from extensions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The endogenous Data Table ``extensions`` has
``coordinates: [extensions, accounts, scenarios]``. It contains three Variables:

- ``V_a`` selects value-added extensions and intermediate accounts
  (:math:`1\times4`).
- ``E_a`` selects CO2 emissions and intermediate accounts (:math:`1\times4`).
- ``E_y`` selects CO2 emissions and final accounts (:math:`1\times1`).

In each case, ``extensions`` defines the rows and ``accounts`` the columns.
The inter-problem Set ``scenarios`` creates four separate instances of each
Variable, rather than adding a matrix dimension. The impact-analysis equations
therefore produce one result per scenario. These results can differ between
scenarios, although ``E_y`` is constrained to its reference value in every case.

The equations belong to the named Problems ``data_processing`` and
``impact_analysis`` in ``problem.yml``. Expressions use the Variable names
directly, for example ``U == u @ diag(X_a)``. The following
:ref:`setup-file step <ioa_mario_setup_files>` shows the original settings files
and explains how these elements are configured.

Work in a separate directory when generating a new model scaffold, so the
completed tutorial materials remain available as a reference.

Generation of model directory
-----------------------------

| Related user guide step: :ref:`generation-of-model-directory`
| Related API: :py:func:`cvxlab.create_model_dir`

This step consists of creating the model directory scaffold with blank settings
file(s) that will later host, sets file, input data and database.

.. code-block:: python

    import cvxlab

    cvxlab.create_model_dir(
        settings_file_type='yml', # use 'xlsx' for model_settings.xlsx
    )

Notice that:

- If arguments ``model_dir_name`` and ``main_dir_path`` are not specified, the
  model directory is created with default name *model* in the *current working
  directory*.
- The argument ``settings_file_type`` defines the format of the setup files. Both
  YAML and Excel formats are supported. The tutorial materials include setup files
  in both formats, so the tutorial can be followed regardless of the choice made
  at this stage.
- At this stage, only the model directory and the setup file templates are
  generated. The sets file, input data file(s), and SQLite database are created
  in later steps.

  - For ``settings_file_type='yml'``: three YAML files are generated in the
    *model* directory, named ``structure_sets.yml``, ``structure_variables.yml``,
    and ``problem.yml``.
  - For ``settings_file_type='xlsx'``: a single Excel workbook named
    ``model_settings.xlsx`` is generated in the *model* directory, with three tabs
    named ``structure_sets``, ``structure_variables``, and ``problem``.


.. _ioa_mario_setup_files:

Fill model setup file(s)
------------------------

Related user guide step: :ref:`fill-model-setup-files`.

Use the supplied settings as a reference to fill the generated setup files.
Choose either the three YAML files or the single Excel workbook below;
both formats define the same model.

.. list-table:: Model settings
  :header-rows: 1
  :widths: 18 36 23 23

  * - Component
    - Defines
    - YAML file
    - Excel workbook / worksheet
  * - Sets
    - Products, accounts, region, extensions, and scenarios, with their filters.
      Only ``scenarios`` has ``split_problem: true``.
    - :download:`structure_sets.yml <materials/model/structure_sets.yml>`
    - :download:`model_settings.xlsx <materials/model/model_settings.xlsx>`:
      ``structure_sets``.
  * - Data Tables and Variables
    - Reference data, scenario shocks, constants, coefficients, and results,
      including variable dimensions and filters.
    - :download:`structure_variables.yml <materials/model/structure_variables.yml>`
    - :download:`model_settings.xlsx <materials/model/model_settings.xlsx>`:
      ``structure_variables``.
  * - Problems and Expressions
    - The equations of ``data_processing`` and ``impact_analysis``,
      solved in that order without an objective function.
    - :download:`problem.yml <materials/model/problem.yml>`
    - :download:`model_settings.xlsx <materials/model/model_settings.xlsx>`:
      ``problem``.

Notice that:

- The coefficient tables and ``use_final`` are endogenous in ``data_processing``
  and exogenous in ``impact_analysis``, allowing their results to pass between
  the two problems. Retain the supplied ``blank_fill: 0`` settings and
  ``value: sum_vector`` constant definition.
- For Excel, keep the worksheet names and column headers unchanged. Each Variable
  occupies one row in ``structure_variables``; repeat its Data Table properties
  and use the Set columns to assign dimensions and filters. Each row in
  ``problem`` contains one expression, identified by ``problem_key``.
- Set coordinates and filter assignments are entered later in ``sets.xlsx``.


Model class instance generation
-------------------------------

| Related user guide step: :ref:`generate-model-class-instance`
| Related class constructor: :py:class:`cvxlab.Model`

Create a Model instance after saving the setup files. Run the following code
from the directory containing model and retain the same Python session for
the subsequent steps.

.. code-block:: python

  import cvxlab

  model = cvxlab.Model(
      log_level='debug',
      model_settings_from='yml',  # use 'xlsx' for model_settings.xlsx
      use_existing_data=False,
      multiple_input_files=False,
      input_data_files_type='xlsx',
      detailed_validation=True,
  )

With use_existing_data=False, CVXlab parses the setup files and generates a
blank sets.xlsx workbook. Fill it before initializing the model environment.
The SQLite database and input workbook are generated later.

Notice that:

- The default model directory is model in the current working directory.
- ``multiple_input_files=False`` generates one ``model/input_data/input_data.xlsx``
  workbook, matching the supplied ``run.py``. Each input Data Table occupies a
  separate worksheet.
- detailed_validation=True provides more detailed validation messages while
  assembling the model.
- use_existing_data=True is intended for a model whose coordinates, database,
  and input files already exist. The from-scratch workflow below uses False.


Fill sets data (model coordinates)
----------------------------------

Related user guide step: :ref:`fill-sets-data`

Fill the generated ``model/sets.xlsx`` using the fictitious classifications
provided with this exercise. They must match the reference SUT in ``concept.xlsx``.
These coordinates align the numerical inputs in the subsequent data-filling step.

The complete assignments are provided in
:download:`sets.xlsx <materials/model/sets.xlsx>`.

The workbook has five worksheets. Keep the generated worksheet names and column
headers unchanged:

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - Worksheet
     - Columns
     - Content
   * - _set_PRODUCTS
     - products_Name
     - goods, services, electricity.
   * - _set_ACCOUNTS
     - accounts_Name, accounts_category
     - manufacturing, services, electricity by non-res, and electricity by res
       are intermediate; final demand is final.
   * - _set_REGION
     - region_Name, region_category
     - domestic and foreign, with the matching category labels.
   * - _set_EXTENSIONS
     - extensions_Name, extensions_category
     - Value added is value_added; CO2 emissions is environmental_flows.
   * - _set_SCENARIOS
     - scenarios_Name
     - reference, domestic_power, power_mix, mixed_case.

Save the workbook before continuing. Filters determine which coordinates appear
in each variable, so their assignments must agree with the intended SUT blocks.


Initialization of data structures
---------------------------------

| Related user guide step: :ref:`data-structures-init`
| Related API: :py:meth:`~cvxlab.Model.initialize_model_environment`

After filling and saving sets.xlsx, initialize the model environment:

.. code-block:: python

  model.initialize_model_environment()

CVXlab loads the coordinates and generates model/database.db and
the single workbook ``model/input_data/input_data.xlsx``. Its worksheets
follow the setup files and coordinates. The database set tables are populated;
the numerical input worksheets are ready to be filled in the next step.


.. _ioa_mario_fill_exogenous_data:

Fill exogenous model data
-------------------------

Related user guide step: :ref:`fill-exogenous-data`

Use the fictitious SUT and extensions in ``concept.xlsx`` to populate
``model/input_data/input_data.xlsx``. The supplied workbook is already filled
and can be used to explore different shocks.

In each worksheet, fill the ``values`` column by matching the generated coordinate
columns to the source data and ``sets.xlsx``. Keep the ``id`` and coordinate
columns unchanged. The row ordering need not match that of the source matrices.

.. list-table:: Input worksheets and model quantities
  :header-rows: 1
  :widths: 23 32 45

  * - Worksheet
    - Variables
    - Values to enter
  * - make_0
    - ``S_0``
    - Reference supply flows.
  * - use_0
    - ``U_0``, ``Y_0``
    - Reference domestic intermediate use and final demand.
  * - imports_0
    - ``IMP_a_0``, ``IMP_y_0``
    - Reference intermediate and final imports.
  * - extensions_0
    - ``V_a_0``, ``E_a_0``, ``E_y_0``
    - Reference value added and production/final-demand CO2 emissions.
  * - total_demand_0
    - ``X_c_0``
    - Reference domestic product output.
  * - total_activity_0
    - ``X_a_0``
    - Reference technology activity.
  * - delta_make
    - ``delta_s``
    - Scenario changes to technology market shares.
  * - delta_use
    - ``delta_u``, ``delta_Y``
    - Scenario changes to domestic use coefficients and final demand.
  * - delta_imports
    - ``delta_imp_a``, ``delta_IMP_y``
    - Scenario changes to import coefficients and final imports.

The six reference worksheets contain scenario-independent data. Fill the three
shock worksheets following the :ref:`shock table in Problem 1
<ioa_mario_data_processing>`:

- ``reference``: all shocks are zero.
- ``domestic_power``: replace intermediate electricity import coefficients
  with equal domestic coefficients (``delta_u = -delta_imp_a`` for the
  affected entries). Transfer the reference final electricity imports to
  domestic final demand through ``delta_Y`` and ``delta_IMP_y``. Leave
  ``delta_s`` at zero.
- ``power_mix``: use ``delta_s`` to reduce the non-renewable electricity
  supply share from :math:`80/122` to zero and increase the renewable share
  from :math:`42/122` to one. All other shocks are zero.
- ``mixed_case``: add the shocks from the two individual scenarios.

Value-added and CO2 coefficients remain at their reference values for each
technology. The generation-mix shock changes the activity of the technologies,
including their different CO2 intensities. It does not impose zero CO2 emissions
on the renewable technology. Final-demand CO2 emissions remain fixed.

``delta_Y`` and ``delta_IMP_y`` change monetary flows, while ``delta_u`` and
``delta_imp_a`` change input coefficients. ``delta_s`` changes dimensionless
market shares; preserve column sums of one and non-negative resulting shares.

The workbook also contains ``coefficients_make``, ``coefficients_use``,
``coefficients_imports``, ``coefficients_extensions``, and ``use_final``.
These tables are exogenous in IA, but their values are calculated by DP and
passed through the sequential solution. Leave their input cells blank.
The constant ``i_y`` is generated from its definition.

Save the workbook before initializing the numerical problems.


Initialization of numerical problem(s)
--------------------------------------

| Related user guide step: :ref:`numerical-problem-init`
| Related API: :py:meth:`~cvxlab.Model.refresh_database_and_initialize_problem`

Import the input data into SQLite and initialize the numerical problems:

.. code-block:: python

  model.refresh_database_and_initialize_problem()

CVXlab validates the symbolic expressions and creates the CVXPY variables and
problems. Each of the two symbolic problems has four scenario instances:
reference, domestic_power, power_mix, and mixed_case.
Coefficient values used by the second problem are supplied by the first during
sequential solution.


Solution of numerical problem(s)
--------------------------------

| Related user guide step: :ref:`numerical-problem-run`
| Related API: :py:meth:`~cvxlab.Model.run_model`

Solve the problems sequentially, following the chain used in the supplied
run.py:

.. code-block:: python

  model.run_model(
      solution_mode='sequential',
      sequential_solution_chain=['data_processing', 'impact_analysis'],
  )

The ``data_processing`` results populate the coefficient and domestic
final-demand parameters used by ``impact_analysis`` for the corresponding
scenario. The five coefficient variables and ``Y`` therefore change role from
endogenous in the first problem to exogenous in the second.

Argument solver can be set to a specific installed solver compatible with CVXPY.
Inspect the logged status of each problem instance before using its results.
After successful solution, endogenous values are available in memory; the next
step exports them to SQLite.


Export endogenous model data
----------------------------

| Related user guide step: :ref:`export-model-results`
| Related API: :py:meth:`~cvxlab.Model.load_results_to_database`

Export the solved endogenous values to the model database:

.. code-block:: python

  model.load_results_to_database()

The coefficient and impact-analysis tables in model/database.db now provide
the solved scenario values for inspection and comparison.


.. _ioa_mario_compare_results:

Compare and interpret the results
---------------------------------

There are several ways to inspect and visualize the results stored in
model/database.db. For convenience, this tutorial uses Power BI: the
:download:`report.pbix <materials/report.pbix>` file supports interactive
exploration of the reference data and scenario results.

Power BI is optional. The same information can be accessed directly through
SQLite queries or a database browser, or loaded into Python using sqlite3
and pandas. Figures can then be created with libraries such as Matplotlib
or Plotly, according to the user's preferred analysis workflow.

Compare ``domestic_power``, ``power_mix``, and ``mixed_case`` with
``reference``. Report total value added, imports, and production CO2 emissions
in their respective units. Use the activity and electricity-import results to
check that each prescribed shock has been implemented.

Compare absolute values and percentage changes relative to ``reference``. Separate intermediate
and final imports when calculating totals. Production CO2 emissions exclude the
fixed final-demand CO2 emissions and CO2 emissions embodied in imports.

Compare ``mixed_case`` with each individual scenario to examine how the shocks
interact. Its results come from a joint solution; they are not the sum of the
individual scenario changes.

.. figure:: images/value_added_power_bi.png
   :alt: Power BI stacked bars showing value added by activity for each scenario and changes relative to reference.
   :width: 100%

   Value added by activity (left) and absolute changes relative to ``reference``
   (right). Values are rounded as displayed in the Power BI report.

Replacing electricity imports with domestic production (``domestic_power``)
raises total value added from about 162 to 183. The renewable generation-mix
shock (``power_mix``) reduces it to about 157: the loss of value added from
non-renewable generation exceeds the gains in the other activities. Combining
the shocks (``mixed_case``) gives about 177, above the reference but below
``domestic_power``.

These results illustrate how the model propagates shocks through production
activities. The inputs are fictitious and do not come from national accounts,
so the magnitudes and direction of these effects should not be interpreted as
empirical evidence about an actual economy.
