.. _ioa_mario_modelling_approach:

Modelling approach
==================

The modelling approach addresses the :ref:`problem statement
<ioa_mario_problem_statement>` through two complementary activities:

- **Reference system (with MARIO).** Select and process raw data to prepare the
  reference SUT, classifications, value-added accounts, and CO2 emissions.
- **Numerical model (with CVXlab).** Use the prepared reference system to derive
  coefficients and apply scenario shocks (Problem 1), then solve the quantity
  model and reconstruct the scenario SUT (Problem 2).

In the current CVXlab exercise, the prepared reference data are replaced by the
fictitious values supplied in ``concept.xlsx``, as explained in the
:doc:`tutorial introduction <0_main>`.


Reference system
----------------

The data and accounting structure must support the requested shocks and impact
indicators. The reference system is therefore prepared according to four
requirements:

- **Domestic scope.** A national model captures effects within the reference
  economy and the associated import requirements. Domestic and imported supply remain distinct;
  production and impacts occurring abroad are outside the assessment.
- **Economic and environmental accounts.** The data must include value added
  and CO2 emissions, consistently linked to production activities.
- **Electricity detail.** Electricity and its generation technologies must be
  distinguishable to represent both the sourcing and generation-mix shocks.
- **Supply-use representation.** A sufficiently detailed symmetric IOT could
  also be used. SUTs are preferred here to keep products and production
  activities distinct and make their relationships explicit.

In the `companion MARIO tutorial`_, MARIO is used to prepare the reference SUT
and extensions, documenting the data sources, units, classifications, and
preparation steps. This activity defines the reference accounting system;
scenario shocks and numerical solution belong to the subsequent CVXlab model.
The prepared data enter that model as exogenous inputs. The block layout below
reflects these requirements: products and
technologies are distinct, domestic and imported flows are separated, and
value added and CO2 emissions occupy dedicated blocks. The notation
is consistent with the companion MARIO tutorial.

.. math::

  \begin{array}{l|cccc}
  & \begin{array}{c}\text{Products}\\\text{(domestic)}\end{array}
    & \text{Technologies}
    & \begin{array}{c}\text{Final}\\\text{Demand}\end{array}
    & \text{Total} \\
  \hline
  \text{Products (domestic)} & - & \mathbf{U}_0 & \mathbf{Y}_0 & \mathbf{X}_{c,0} \\
  \text{Technologies} & \mathbf{S}_0 & - & - & \mathbf{X}_{a,0} \\
  \text{Products (imports)} & - & \mathbf{IMP}_{a,0} & \mathbf{IMP}_{y,0} & - \\
  \text{Value added} & - & \mathbf{V}_{a,0} & - & - \\
  \text{CO2 emissions} & - & \mathbf{E}_{a,0} & \mathbf{E}_{y,0} & - \\
  \end{array}

The subscript :math:`0` denotes the reference accounting period. The subscript
:math:`c` identifies products (commodities), :math:`a` identifies technologies
(activities), and :math:`y` identifies final-demand categories. Dashes denote blocks
not represented by the model. The reference blocks are:

- :math:`\mathbf{S}_0`: supply table.
- :math:`\mathbf{U}_0`: domestic intermediate use.
- :math:`\mathbf{Y}_0`: domestic final demand.
- :math:`\mathbf{IMP}_{a,0}`: imports (intermediate).
- :math:`\mathbf{IMP}_{y,0}`: imports (final demand).
- :math:`\mathbf{V}_{a,0}`: value added by technology.
- :math:`\mathbf{E}_{a,0}`: CO2 emissions by technology.
- :math:`\mathbf{E}_{y,0}`: CO2 emissions associated with final demand.
- :math:`\mathbf{X}_{c,0}`: total demand by product.
- :math:`\mathbf{X}_{a,0}`: total activity by technology.

.. _ioa_mario_numerical_model:

Numerical model
---------------

CVXlab takes the reference system as input and implements the mathematical
relationships and scenario assumptions. Two numerical problems are solved
sequentially: ``Problem 1 - Data Processing`` and ``Problem 2 - Impact Analysis``.
Here, data processing denotes the calculation of model coefficients and the
application of scenario shocks, following the preparation of the reference
dataset with MARIO.


.. _ioa_mario_data_processing:

Problem 1 - Data Processing
~~~~~~~~~~~~~~~~~~~~~~~~~~~

This numerical problem prepares the coefficient tables and domestic final demand
that will be supplied to the impact analysis. Reference coefficients are derived 
from the SUT, and scenario assumptions specify how these coefficients and
final-demand flows change, represented by additive shocks denoted by :math:`\Delta`.

Input-coefficient shocks modify inputs per unit of activity. Final-demand shocks
modify flows. The supply-technology shock changes electricity production shares
through :math:`\Delta\mathbf{s}` in ``power_mix`` and ``mixed_case``;
shares retain their reference values in the other scenarios. Value-added and
CO2 emission coefficients remain at their reference values for each technology
in every scenario.

The data-processing problem calculates the five coefficient tables and domestic
final demand below. A hat denotes the diagonal matrix formed from a vector, and the
superscript :math:`-1` denotes its inverse. Entries in the Products and
Technologies columns are coefficients.

In the table below, red symbols on the left-hand side denote endogenous variables
calculated in this problem. Reference data and prescribed shocks are exogenous
inputs and remain in the standard text colour.

.. math::

  \begin{array}{l|ccc}
    & \begin{array}{c}\text{Products}\\\text{(domestic)}\end{array}
    & \text{Technologies}
    & \begin{array}{c}\text{Final}\\\text{Demand}\end{array} \\
  \hline
  \text{Products (domestic)} & - & {\color{red}\mathbf{u}}=\mathbf{U}_0\widehat{\mathbf{X}}_{a,0}^{-1}+
    \Delta\mathbf{u} & {\color{red}\mathbf{Y}}=\mathbf{Y}_0+\Delta\mathbf{Y} \\
  \text{Technologies} & {\color{red}\mathbf{s}}=\mathbf{S}_0\widehat{\mathbf{X}}_{c,0}^{-1}+\Delta\mathbf{s}
    & - & - \\
  \text{Products (imports)} & - & {\color{red}\mathbf{imp}_a}=\mathbf{IMP}_{a,0}\widehat{\mathbf{X}}_{a,0}^{-1}+
    \Delta\mathbf{imp}_a & - \\
  \text{Value added} & - & {\color{red}\mathbf{v}}=\mathbf{V}_{a,0}\widehat{\mathbf{X}}_{a,0}^{-1} & - \\
  \text{CO2 emissions} & - & {\color{red}\mathbf{e}}=\mathbf{E}_{a,0}\widehat{\mathbf{X}}_{a,0}^{-1} & - \\
  \end{array}

- :math:`\mathbf{u}`: domestic use coefficients.
- :math:`\mathbf{s}`: market shares coefficients.
- :math:`\mathbf{imp}_a`: imported product coefficients.
- :math:`\mathbf{v}`: value added coefficients.
- :math:`\mathbf{e}`: CO2 emission coefficients.
- :math:`\mathbf{Y}`: domestic final demand.


The table below specifies how the :math:`\Delta` terms represent the scenarios.
The final-import shock :math:`\Delta\mathbf{IMP}_y` is applied in Problem 2,
alongside the calculation of intermediate imports.

.. list-table::
  :header-rows: 1
  :widths: 16 42 42

  * - Exogenous shock variables
    - ``domestic_power``
    - ``power_mix``
  * - :math:`\Delta\mathbf{u}`, :math:`\Delta\mathbf{imp}_a`
    - Replace imported electricity inputs with domestic electricity for all
      intermediate technologies: increase domestic use coefficients and decrease
      import coefficients by the same amounts.
    - :math:`-`
  * - :math:`\Delta\mathbf{Y}`, :math:`\Delta\mathbf{IMP}_y`
    - Replace final electricity imports with domestic supply: increase domestic
      final demand and decrease final imports by the same amounts.
    - :math:`-`
  * - :math:`\Delta\mathbf{s}`
    - :math:`-`
    - Represents the change in domestic electricity generation shares by technology.

Notes:

- In the ``reference`` scenario, all :math:`\Delta` variables are zero, so the
  calculated coefficients and domestic final demand reproduce the reference values.
- In ``mixed_case``, the delta variables are simply the sum of the shock arrays 
  of the two scenarios above.
- Final-demand CO2 emissions retain their reference values in all
  scenarios.
- The prepared coefficient tables and domestic final demand are prescribed inputs
  to Problem 2. In particular, final demand is exogenous to the impact analysis
  model, in line with the exogenous nature of final demand in the Leontief model.


.. _ioa_mario_impact_analysis:

Problem 2 - Impact analysis
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The two equations in the **Total** column form the **Leontief quantity model**. They
determine total domestic product demand and total technology activity simultaneously,
using the coefficients and domestic final demand prepared in Problem 1. The remaining
equations reconstruct the scenario flows from these quantities.

The same colour convention applies: symbols highlighted in red identify endogenous
variables calculated in this problem. The quantities prepared in Problem 1,
including domestic final demand, are exogenous inputs here and remain in the
standard text colour. Final imports are calculated directly from their reference
flows and scenario shocks in this problem; they do not enter the quantity equations.

The scenario SUT combines domestic final demand prepared in Problem 1 with
flows derived from the solved products demand and technology activity vectors.
In the table below, :math:`\mathbf{Y}` is a prescribed input, while the other
flows are calculated in Problem 2. CO2 emissions associated
with final demand retain their reference values.

.. math::

  \begin{array}{l|cccc}
  & \begin{array}{c}\text{Products}\\\text{(domestic)}\end{array}
    & \text{Technologies}
    & \begin{array}{c}\text{Final}\\\text{Demand}\end{array}
    & \text{Total} \\
  \hline
  \text{Products (domestic)} & - & {\color{red}\mathbf{U}}=\mathbf{u}{\color{red}\widehat{\mathbf{X}}_a} &
    \mathbf{Y} & {\color{red}\mathbf{X}_c}=\mathbf{u}\,{\color{red}\mathbf{X}_a}+\mathbf{Y}\,\mathbf{i}_y \\
  \text{Technologies} & {\color{red}\mathbf{S}}=\mathbf{s}{\color{red}\widehat{\mathbf{X}}_c} & - & -
    & {\color{red}\mathbf{X}_a}=\mathbf{s}\,{\color{red}\mathbf{X}_c} \\
  \text{Products (imports)} & - & {\color{red}\mathbf{IMP}_a}=\mathbf{imp}_a{\color{red}\widehat{\mathbf{X}}_a}
    & {\color{red}\mathbf{IMP}_y}=\mathbf{IMP}_{y,0}+\Delta\mathbf{IMP}_y & - \\
  \text{Value added} & - & {\color{red}\mathbf{V}_a}=\mathbf{v}{\color{red}\widehat{\mathbf{X}}_a} & - & - \\
  \text{CO2 emissions} & - & {\color{red}\mathbf{E}_a}=\mathbf{e}{\color{red}\widehat{\mathbf{X}}_a}
    & {\color{red}\mathbf{E}_y}=\mathbf{E}_{y,0} & - \\
  \end{array}

- :math:`\mathbf{X}_c`: total product demand (decision variable).
- :math:`\mathbf{X}_a`: total technology activity (decision variable).
- :math:`\mathbf{U}`: domestic use table.
- :math:`\mathbf{S}`: make table.
- :math:`\mathbf{IMP}_a`: intermediate imports table.
- :math:`\mathbf{IMP}_y`: final imports prescribed by reference flows and shocks.
- :math:`\mathbf{V}_a`: value added table.
- :math:`\mathbf{E}_a`: CO2 emissions by production activity.
- :math:`\mathbf{E}_y`: CO2 emissions associated with final demand, held at reference values.
- :math:`\mathbf{i}_y`: sum vector. A column vector of ones with one entry per
  final-demand category.

The impact of the structural changes in each scenario is assessed by comparing
the reconstructed scenario SUT above with the ``reference`` SUT.


.. _companion MARIO tutorial: https://tutorials.marioproject.com/preparing-supply-use-data-for-cvxlab/index.html
