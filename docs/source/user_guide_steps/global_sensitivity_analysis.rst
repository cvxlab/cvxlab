.. _global-sensitivity-analysis:

Global Sensitivity Analysis
===========================

CVXlab supports *Global Sensitivity Analysis (GSA)*, using the
`SALib <https://salib.readthedocs.io/>`_ library for sampling
and sensitivity-analysis methods.

GSA extends the standard :ref:`user_guide` workflow. The steps below describe
only the additional settings and actions required for GSA; all other modeling
procedures remain unchanged. See also the :ref:`production-planning tutorial
<tutorial-production-planning>` for a worked example.

.. list-table:: GSA workflow at a glance
   :header-rows: 1
   :widths: 38 62

   * - Step
     - GSA-specific action
   * - 1. Conceptual model definition
     - Identify uncertain exogenous parameters and output variables of interest.
   * - 2. Generate the model directory
     - Set ``uncertainty=True`` in ``cvxlab.create_model_dir()``.
   * - 3. Fill model setup files
     - Mark relevant data tables with ``uncertainty_enabled=True`` and scalar
       output variables with ``uncertainty_measure=True``.
   * - 4. Create a Model instance
     - Set ``uncertainty=True`` in ``cvxlab.Model()``.
   * - 5. Fill set coordinates
     - Follow the standard procedure; no additional GSA-specific action.
   * - 6. Initialize data structures
     - Generate the database and input files, including uncertainty-related fields.
   * - 7. Fill exogenous data
     - Identify uncertain parameters and specify sampling bounds and optionally groups.
   * - 8. Configure uncertainty analysis
     - Specify sampling and GSA methods through ``uncertainty_settings()``.
   * - 9. Run uncertainty analysis
     - Use ``run_uncertainty()`` to sample, solve, collect outputs and compute indices.

Conceptual model definition
---------------------------

The conceptual model definition should follow the standard procedure described in
:ref:`Conceptual model definition <conceptual-model-definition>`.

When planning a GSA, the user should identify which exogenous model
parameters are to be treated as uncertain and select the model output variables
of interest (uncertainty measures) for the sensitivity analysis.

Generate the model directory
----------------------------

Follow :ref:`generation-of-model-directory`, with the additional setting
``uncertainty=True`` to enable uncertainty analysis.

.. code-block:: python

   import cvxlab

   cvxlab.create_model_dir(
       settings_file_type="xlsx",  # or "yml"
       uncertainty=True,
   )


Fill model setup files
----------------------

Follow :ref:`fill-model-setup-files`. Set definitions remain unchanged,
while the ``Data Tables and Variables`` section requires two additional
fields for GSA:

- ``uncertainty_enabled`` (data-table level): identifies tables that may
  contain uncertain parameters. Not all parameters within the table need
  to be uncertain. Default: ``False``.

- ``uncertainty_measure`` (variable level): identifies model outputs for
  sensitivity analysis. Only scalar variables of dimension ``(1, 1)``
  can be selected. At least one uncertainty measure must be defined
  to compute sensitivity indices. Default: ``False``.

.. tabs::

   .. group-tab:: YAML

      File: ``structure_variables.yml``

      .. code-block:: yaml

         <data_table_key>:
           description: <str>
           type: <str>
           coordinates: [<set_key_1>, ...]
           uncertainty_enabled: <bool>
           variables_info:
             <variable_key>:
               type: <str>
               uncertainty_measure: <bool>
               ...

   .. group-tab:: XLSX

      File: ``model_settings.xlsx`` | tab ``structure_variables``

      .. list-table::
         :header-rows: 1

         * - data_table_key
           - type
           - coordinates
           - uncertainty_enabled
           - variable_key
           - uncertainty_measure
         * - <data_table_key>
           - <str>
           - <set_key_1>, ...
           - <bool>
           - <variable_key>
           - <bool>

Create a Model instance
-----------------------

Follow :ref:`generate-model-class-instance`. Enable the uncertainty
functionality when instantiating the model:

.. code-block:: python

   model = cvxlab.Model(
       model_settings_from="xlsx",  # or "yml"
       uncertainty=True,
       use_existing_data=False,
   )

The ``uncertainty`` argument defaults to ``False``.

Fill set coordinates and initialize data structures
---------------------------------------------------

Complete ``sets.xlsx`` according to :ref:`fill-sets-data`, then initialize
the model environment as described in :ref:`data-structures-init`:

.. code-block:: python

   model.initialize_model_environment()

No additional GSA-specific action is required for these steps. For tables
marked ``uncertainty_enabled=True``, the generated SQLite database and
exogenous input files include additional uncertainty-related fields.

Fill exogenous model data
-------------------------

Follow :ref:`fill-exogenous-data` and populate the generated input files.
Each row represents one parameter associated with a combination of set
coordinates. For uncertainty-enabled tables, the additional columns are:

.. list-table:: Uncertainty-related input fields
   :header-rows: 1
   :widths: 30 70

   * - Field
     - Description
   * - ``is_uncertain``
     - ``True`` to sample the parameter; ``False`` to use the deterministic
       value in ``values``.
   * - ``lower_bound``
     - Required lower sampling bound when ``is_uncertain=True``.
   * - ``upper_bound``
     - Required upper sampling bound, greater than ``lower_bound``.
   * - ``uncertainty_group_name``
     - Optional group identifier for parameters analyzed together. Parameters
       belonging to the same group must share the same group name. When grouped
       sampling is enabled, each uncertain parameter must be assigned to a group.

Currently, CVXlab supports only uniform distributions for uncertain
parameters.

Configure uncertainty settings
------------------------------

Before running the model, select a sampling method and, optionally, a GSA
method through :py:meth:`cvxlab.Model.uncertainty_settings`.

.. code-block:: python

   model.uncertainty_settings(
       sampling_method="morris",
       gsa_method="morris",
       sampling_kwargs={
           "N": 100,
           "num_levels": 4,
           "optimal_trajectories": 10,
           "seed": 123,
       },
       gsa_kwargs={"print_to_console": True},
   )

.. list-table:: ``uncertainty_settings()`` arguments
   :header-rows: 1
   :widths: 25 60 15

   * - Argument
     - Description
     - Default
   * - ``sampling_method``
     - SALib sampler: ``"morris"``, ``"sobol"`` or ``"latin"``.
     - Required
   * - ``gsa_method``
     - Analysis method: ``"morris"``, ``"sobol"``, ``"delta"`` or
       ``"rbd_fast"``. ``None`` skips the GSA calculation.
     - ``None``
   * - ``sampling_kwargs``
     - Method-specific arguments passed to the sampler.
     - ``None``
   * - ``gsa_kwargs``
     - Method-specific arguments passed to the analyzer.
     - ``None``
   * - ``groups``
     - Analyze uncertainty groups; supported for Morris and Sobol sampling.
     - ``False``
   * - ``measures``
     - Selected uncertainty measures; ``None`` includes all marked measures.
     - ``None``
   * - ``scenarios``
     - Selected scenarios; ``None`` includes all scenarios.
     - ``None``
   * - ``save_samples``
     - Export sampled inputs.
     - ``True``
   * - ``save_measures``
     - Export collected model outputs.
     - ``True``
   * - ``save_gsa``
     - Export sensitivity indices, if a GSA method is selected.
     - ``True``
   * - ``temp_save``
     - Progressively save output measures; requires ``save_measures=True``.
     - ``True``
   * - ``file_format``
     - Format of exported uncertainty results.
     - ``"xlsx"``

The contents of ``sampling_kwargs`` and ``gsa_kwargs`` depend on the selected
method. Refer to the `SALib documentation <https://salib.readthedocs.io/>`_
for the available method-specific arguments.

Run uncertainty analysis
------------------------

Call :py:meth:`cvxlab.Model.run_uncertainty` to load and validate exogenous
data, generate or reuse samples, initialize the numerical problems, and solve
them for each sampled input combination. The method collects marked
uncertainty measures and computes sensitivity indices when ``gsa_method`` is
specified. 

.. code-block:: python

   model.run_uncertainty(
       verbose=False,
       solver="GUROBI",
       solver_settings={
           "DualReductions": 0,
           "reoptimize": True,
       },
       n_parallel=4,
       convergence_monitoring=False,
   )

Besides the standard options documented in :ref:`numerical-problem-run`,
``run_uncertainty()`` provides:

- ``resume`` (default ``False``): resume an interrupted uncertainty campaign
  using existing samples and temporarily saved results.
- ``n_parallel`` (default ``None``): number of model evaluations to execute
  concurrently in separate local processes.  The value should be
  selected according to the available CPU cores and RAM, considering
  the computational and memory requirements of each model evaluation. If ``None``, samples are evaluated
  sequentially.

The uncertainty analysis generates the following output files:

- ``uncertainty_samples``: sampled values of the uncertain input parameters.
- ``uncertainty_measures``: model outputs and solution status for each sample.
- ``GSA_analysis``: sensitivity indices computed for the selected uncertainty
  measures, when GSA is enabled.

The output file format (``xlsx``, ``csv``, or ``parquet``) is determined by ``file_format`` in the uncertainty
settings.