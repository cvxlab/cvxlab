.. _tutorial-ioa-mario:

Economy-wide impact assessment
==============================

This tutorial is designed as a **twin tutorial** with the
`MARIO <https://www.marioproject.com/en/latest/index.html>`_ Python package.
The two packages address an economy-wide impact assessment example using
Leontief's Input-Output Analysis, covering complementary stages of the workflow.

.. warning::

  This tutorial is being finalized. The MARIO exercise will use real empirical
  data for Italy; the reference period is still to be selected. The CVXlab
  exercise currently uses the fictitious data in
  :download:`concept.xlsx <materials/concept.xlsx>`, also supplied in the model
  input files. These small tables make it easy to change inputs and explore
  the model's response. The two exercises therefore illustrate the same
  modelling approach with different numerical datasets at this stage.

Environment setup
-----------------

With Conda installed, open Anaconda Prompt on Windows or a terminal with Conda
available on macOS/Linux. Copy and run the following commands to create a
dedicated Python 3.11 environment and install both packages:

.. code-block:: bash

   conda create --name cvxlab-mario python=3.11 pip --yes
   conda activate cvxlab-mario
   python -m pip install --upgrade pip
   python -m pip install cvxlab mariopy
   python -m pip check
   python -c "import cvxlab, mario; print('CVXlab and MARIO imported successfully')"

MARIO is installed as ``mariopy`` and imported in Python as ``mario``.
For subsequent sessions, activate the environment with
``conda activate cvxlab-mario`` before running the tutorial code.
See :doc:`CVXlab installation </installation>` and
`MARIO installation <https://www.marioproject.com/en/latest/get_started/index.html>`_
for further details.


.. _ioa_mario_problem_statement:

Problem statement
-----------------

.. admonition:: Assessment task

  Carry out a **comparative-static assessment** of the socio-economic and
  environmental impacts of changes in Italy's electricity supply. Starting
  from the observed economy in a selected reference period, compare the
  baseline with alternative configurations obtained by applying two shocks,
  separately and jointly: **replacing electricity imports with domestic
  production**, and **turning the domestic electricity generation mix entirely
  to renewable sources**.

  All scenarios share the same reference period. Exogenous inputs not affected
  by the specified shocks retain their reference values, while production
  levels and the resulting impacts are determined by the model. The comparison
  concerns alternative configurations of the reference economy, not its
  evolution over time.

  Consider the following scenarios:

  .. list-table::
    :header-rows: 1
    :widths: 20 80

    * - Scenario
      - Description
    * - ``reference``
      - The observed economic structure for the selected reference period,
        used as the baseline for comparison.
    * - ``domestic_power``
      - Replace electricity imports serving intermediate and final demand
        with domestic supply.
    * - ``power_mix``
      - Change the domestic electricity generation mix to 100% renewable sources,
        keeping the other exogenous inputs at their reference values.
    * - ``mixed_case``
      - Combine the two transformations above.


  Calculate the changes in **value added**, **imports**, and **CO2 emissions from
  production activities** relative to ``reference`` scenario.
  Compare the combined scenario with the individual shocks to examine their
  joint effects.

  To carry out the assessment:

  - **Prepare suitable data with MARIO.** Select and justify a database and
    reference period appropriate to the questions above. Check whether its
    classifications and detail can distinguish electricity, its generation
    technologies, and domestic and imported supply. Prepare the required
    economic and extension data, documenting any additional sources,
    transformations, or aggregation choices.
  - **Formulate and solve a suitable model with CVXlab.** Define the economic
    relationships and translate each shock into changes in the model's inputs
    or structure. Solve the scenarios and reconstruct the quantities needed
    for comparison.
  - **Make the assumptions explicit.** State what is held fixed, what changes
    in each scenario, and how electricity generation and imports are
    represented. Distinguish observed data and policy targets from additional
    modelling assumptions, and interpret the results within that scope.


.. _ioa_mario_workflow:

Tutorial workflow
-----------------

Follow the three pages below to work through the mathematical approach, data
preparation, and model implementation:

1. :doc:`Modelling approach <1_approach>`: Understand the economic
   relationships, mathematical formulation, and assumptions used to represent
   the shocks.

2. :doc:`MARIO tutorial <2_mario>`: continue to the companion tutorial
   on the MARIO website. The tutorial covers the process of selecting the preferred
   database, downloading and parsing it, and preparing the inputs for CVXlab.

3. :doc:`CVXlab tutorial <3_cvxlab>`: define the model in CVXlab, specify the
   scenario shocks, solve the four scenarios,
   and compare and interpret their results.

The reference SUT, classifications, and extensions provide the intended link
between the two packages. For the current CVXlab exercise, read the modelling
approach and use the supplied fictitious inputs directly.


.. _ioa_mario_materials:

Tutorial materials
------------------

In the :download:`zip directory <ioa_mario.zip>`, the materials related
to this tutorial are available, including:

- ``run.py`` file: Python script with the complete workflow of the tutorial,
  including code and comments.
- ``concept.xlsx`` file: Excel workbook with the conceptual model definition,
  solving the model with the built-in solver. Useful for understanding how the
  model works and the expected results. The concept model is a simplified version
  of the model developed in this tutorial.
- ``model`` directory: model directory generated by CVXlab, containing: model settings
  (available in both *xlsx* and *YAML* formats), sets file sets.xlsx, SQLite file
  database.db.


.. toctree::
  :maxdepth: 1
  :hidden:

  Modelling approach <1_approach>
  Handling data with MARIO <2_mario>
  Problem formulation with CVXlab <3_cvxlab>
