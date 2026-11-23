.. _tutorial-gsa:

Production planning - Global Sensitivity Analysis
====================================================

This tutorial illustrates how to perform Global Sensitivity Analysis (GSA) in CVXLab, 
using the production planning model introduced in :ref:`tutorial-production-planning` as a 
starting point.

Energy and material availability are now treated as uncertain parameters, and GSA is used
to determine their relative influence on profit variability through Sobol sampling and 
variance-based sensitivity indices.

The original scenario-based formulation is replaced by a single optimization problem in which
energy and material availability are modeled as uncertain parameters.

.. _problem-statement:

.. admonition:: Problem statement

   A production system manufactures two products with constant unit profit,
   energy consumption and material consumption:

   .. math::

      \begin{array}{c|cc}
        & product_1 & product_2 \\
        \hline
        c\;[\mathrm{€/unit}] & 1.0 & 2.2 \\
        e\;[\mathrm{kWh/unit}] & 1.7 & 3.5 \\
        m\;[\mathrm{kg/unit}] & 0.5 & 1.2
      \end{array}

   The available energy :math:`E` and material :math:`M` are uncertain, with
   bounds :math:`E\in[250,300]` kWh and :math:`M\in[60,90]` kg.
   The objective is to maximize total profit :math:`P` subject to these resources.


Conceptual model definition
---------------------------

Related user guide step: :ref:`conceptual-model-definition`.

.. rubric:: Defining Sets

Sets defined for the model are summarized in the table below.

.. list-table:: Sets of the tutorial model
   :header-rows: 1
   :widths: 20 10 40 10 20

   * - Set name
     - Symbol
     - Coordinates
     - Cardinality
     - Set type
   * - Products
     - :math:`p`
     - :math:`product_1`, :math:`product_2`
     - 2
     - Dimension set
   * - Attributes
     - :math:`a`
     - :math:`energy`, :math:`material`, :math:`profit`
     - 3
     - Dimension set
   * - Availability_energy
     - :math:`E`
     - :math:`energy`
     - 1
     - Dimension set
   * - Availability_material
     - :math:`M`
     - :math:`material`
     - 1
     - Dimension set

In this formulation, the inter-problem sets from :ref:`tutorial-production-planning` 
used to represent different
resource availability scenarios are removed. Instead, two dimension sets
(``Availability_energy`` and ``Availability_material``) are introduced
to define the domains of the corresponding uncertain parameters.


.. rubric:: Defining Data Tables and related Variables

For the GSA, two elements must be identified:

- **Uncertain inputs:** Model parameters whose values are uncertain.
  In this example, energy availability (:math:`E`) and material
  availability (:math:`M`) are treated as uncertain inputs, whose
  values can vary within specified bounds.

- **Uncertainty measures:** Model outputs of interest whose variability
  is analyzed to quantify the influence of uncertain inputs.
  In this example, the uncertainty measure is total profit (:math:`P`).

Since total profit was previously calculated directly in the objective
function, an additional endogenous variable :math:`P` is introduced
to explicitly represent it.

All other elements remain unchanged from the
:ref:`tutorial-production-planning` tutorial.

.. list-table:: Data Tables and Variables relevant to GSA
   :header-rows: 1
   :widths: 20 15 15 20 30

   * - Data Table
     - Type
     - Variable
     - Role in GSA
     - Description
   * - ``energy_avail``
     - Exogenous
     - :math:`E`
     - Uncertain input
     - Available energy (kWh)
   * - ``material_avail``
     - Exogenous
     - :math:`M`
     - Uncertain input
     - Available material (kg)
   * - ``total_profit``
     - Endogenous
     - :math:`P`
     - Uncertainty measure
     - Total production profit (€)

.. rubric:: Defining Problem and related Expressions

Since total profit is now explicitly represented by :math:`P`, an additional
equation is introduced:

.. math::

   P = c \cdot x'

The optimization problem is therefore formulated as:

.. math::

   \begin{aligned}
   \max \quad & P \\
   \text{s.t.} \quad
   & P = c \cdot x' \\
   & e \cdot x' - E \leq 0 \\
   & m \cdot x' - M \leq 0 \\
   & x \geq 0
   \end{aligned}


Generation of model directory
-----------------------------

Related user guide step: :ref:`generation-of-model-directory`.

The model directory is generated as in the deterministic tutorial.
However, to enable the GSA functionalities, the parameter
``uncertainty=True`` must be specified when calling
``cvxlab.create_model_dir()``.

.. code-block:: python

   import cvxlab

   cvxlab.create_model_dir(
       settings_file_type="xlsx",  # or "yml"
       uncertainty=True,
   )


Fill model setup file(s)
------------------------

Related user guide step: :ref:`fill-model-setup-files`.

.. rubric:: Defining model sets

The Sets are defined in the setup files following the same procedure
as in the :ref:`tutorial-production-planning`, using the updated
set structure described above.

.. rubric:: Defining model Data Tables and Variables

The Data Tables and Variables are defined as in the
:ref:`tutorial-production-planning`, with two additional settings
required for GSA:

- ``uncertainty_enabled=True`` is defined at the Data Table level
  to identify tables that may contain uncertain parameters.
  Here, it is enabled for ``energy_avail`` and ``material_avail``.

- ``uncertainty_measure=True`` is defined at the Variable level
  to identify model outputs for which sensitivity indices are computed.
  Only scalar variables can be selected as uncertainty measures.
  Here, it is enabled for total profit (:math:`P`).

The corresponding setup definitions are shown below.

.. tabs::

   .. group-tab:: YAML

      File: ``structure_variables.yml``

      .. code-block:: yaml

         energy_avail:
           description: energy availability
           type: exogenous
           coordinates: [Availability_energy]
           uncertainty_enabled: True
           variables_info:
             E:

         material_avail:
           description: material availability
           type: exogenous
           coordinates: [Availability_material]
           uncertainty_enabled: True
           variables_info:
             M:

         total_profit:
           description: total production profit
           type: endogenous
           coordinates: [Attributes]
           variables_info:
             P:
               uncertainty_measure: True
               Attributes:
                 dim: rows
                 filters: {type: profit}

   .. group-tab:: XLSX

      File: ``model_settings.xlsx`` | tab ``structure_variables``

      .. list-table::
         :header-rows: 1
         :align: center

         * - table_key
           - description
           - type
           - coordinates
           - uncertainty_enabled
           - variables_info
           - uncertainty_measure
           - Attributes
         * - energy_avail
           - energy availability
           - exogenous
           - Availability_energy
           - True
           - E
           -
           -
         * - material_avail
           - material availability
           - exogenous
           - Availability_material
           - True
           - M
           -
           -
         * - total_profit
           - total production profit
           - endogenous
           - Attributes
           -
           - P
           - True
           - dim: rows, filters: {type: profit}

All other Data Tables and Variables retain their original definitions,
as described in the :ref:`tutorial-production-planning`.

.. rubric:: Defining model symbolic problem

Total profit, previously defined implicitly in the objective function, 
is now explicitly represented by :math:P. The objective function is updated 
accordingly, while the remaining constraints are unchanged.

.. tabs::

   .. group-tab:: YAML

      File: ``problem.yml``

      .. code-block:: yaml

         objective: Maximize(P)
         expressions:
           - P == c @ tran(x)
           - e @ tran(x) - E <= 0
           - m @ tran(x) - M <= 0
           - x >= 0
         description:
           - maximization of total profit
           - total profit definition
           - energy use less than endowment
           - material use less than endowment
           - positive products supply

   .. group-tab:: XLSX

      File: ``model_settings.xlsx`` | tab ``problem``

      .. list-table::
         :header-rows: 1
         :align: center

         * - objective
           - expressions
           - description
         * - Maximize(P)
           -
           - maximization of total profit
         * -
           - P == c @ tran(x)
           - total profit definition
         * -
           - e @ tran(x) - E <= 0
           - energy use less than endowment
         * -
           - m @ tran(x) - M <= 0
           - material use less than endowment
         * -
           - x >= 0
           - positive products supply

Model class instance generation
-------------------------------
Related user guide step: :ref:`generate-model-class-instance`.

Uncertainty analysis is now enabled by setting ``uncertainty=True``
when creating the model instance.

.. code-block:: python

   model = cvxlab.Model(
       model_settings_from="xlsx",  # or "yml"
       uncertainty=True,
       use_existing_data=False,
   )

Fill sets data and initialize data structures
---------------------------------------------

Fill ``sets.xlsx`` with the two product names, the three attribute names
(with matching ``type`` filters), and one coordinate for each availability set.
Then generate the blank database and input files:

.. code-block:: python

   model.initialize_model_environment()

Fill exogenous model data
-------------------------

Related user guide step: :ref:`fill-exogenous-data`.


In ``input_data.xlsx``, fill deterministic tables as usual, using the unit
coefficients from the problem statement for ``products_data``.

For the uncertain availability parameters, leave ``values`` empty,
set ``is_uncertain=True``, and specify the ``lower_bound`` and
``upper_bound`` defining their uncertainty ranges.

In this example, uncertainties are not grouped, so the ``uncertainty_group_Name`` column is left empty.




.. list-table:: Uncertain input data
   :header-rows: 1

   * - Table
     - ``is_uncertain``
     - ``lower_bound``
     - ``upper_bound``
     - ``uncertainty_group_Name``
   * - ``energy_avail``
     - ``True``
     - 250
     - 300
     -
   * - ``material_avail``
     - ``True``
     - 60
     - 90
     -

Uncertainty settings and model run
------------------------------------

The example below configures Sobol sampling and computes first-order and
total-order sensitivity indices for the profit measure ``P``.

.. code-block:: python

   model.uncertainty_settings(
       sampling_method="sobol",
       gsa_method="sobol",
       sampling_kwargs={"N": 120},
   )

   model.run_uncertainty(
       solver="SCIPY",
   )

``run_uncertainty()`` loads the exogenous data, generates the sample matrix,
solves the model for each sampled input combination, collects ``P`` and
computes the sensitivity indices. Refer to :py:meth:`cvxlab.Model.run_uncertainty`
for additional execution options.

Analysis of results
-------------------

.. rubric:: Model outputs

The uncertainty analysis generates three output files:

- ``uncertainty_samples.xlsx``: sampled values of the uncertain inputs.
- ``uncertainty_measures.xlsx``: model outputs and solution status for each run.
- ``GSA_analysis.xlsx``: computed sensitivity indices.

In this example, Sobol sampling generates 720 input combinations
(:math:`N=120`, :math:`D=2`),
all successfully evaluated (``status=optimal``).

Total profit ranges from 120.30 to 176.75 €, with a mean of 147.97 €.

.. rubric:: Sensitivity indices

Sobol sensitivity indices quantify how uncertain inputs contribute to
the variance of the model output:

- **First-order indices (S1)** measure the fraction of output variance
  attributable to the main effect of each input, excluding interactions.
  They are useful for **factor prioritization**, identifying which
  uncertainties should be reduced first to achieve the greatest expected
  reduction in output variance.

- **Total-order indices (ST)** measure the contribution of each input
  to output variance, including all interactions with other inputs.
  They are useful for **factor fixing**, identifying inputs whose
  uncertainty can potentially be neglected without substantially
  affecting output variability.


.. list-table:: Sobol sensitivity indices for total profit (:math:`P`)
   :header-rows: 1
   :widths: 45 25 25

   * - Uncertain parameter
     - S1
     - ST
   * - Energy availability (:math:`E`)
     - 0.006
     - 0.026
   * - Material availability (:math:`M`)
     - 0.931
     - 0.939

.. rubric:: Factor prioritization

Material availability has the largest first-order index
(:math:`S1=0.931`), indicating that its main effect explains
approximately 93% of the total profit variance. Energy availability
has a much smaller first-order contribution (:math:`S1=0.006`).

Therefore, reducing uncertainty in material availability is the
priority for reducing the variance of total profit within the
specified input ranges.

.. rubric:: Factor fixing

Energy availability has a low total-order index
(:math:`ST=0.026`), indicating a limited overall contribution
to profit variability, even when interactions are included.
It is therefore a potential candidate for factor fixing.

In contrast, material availability has a high total-order index
(:math:`ST=0.939`) and should not be neglected.

The relatively small differences between S1 and ST suggest that
interaction effects are limited.
