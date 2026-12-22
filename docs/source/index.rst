:html_theme.sidebar_secondary.remove:

.. role:: accent
   :class: cvxlab-accent

.. |br| raw:: html

   <br>

.. rst-class:: cvxlab-home

Algebraic modelling :accent:`laboratory` |br| in Python
=======================================================

.. container:: cvxlab-home-intro

   .. raw:: html

      <hr class="cvxlab-intro-divider">

   - :octicon:`code-square;1em` **Define models.** Settings and Expressions in YAML or Excel.
   - :octicon:`database;1em` **Organize data.** Centralized data management in SQLite.
   - :octicon:`cpu;1em` **Solve problems.** Powerful `CVXPY <https://www.cvxpy.org/>`_ engine embedded.
   - :octicon:`git-branch;1em` **Connect models.** Parallel, sequential, or integrated workflows.

.. container:: cvxlab-home-meta

   .. raw:: html

      <hr class="cvxlab-intro-divider">

   **Version:** |version| | **Date:** |today|

   `PyPI <https://pypi.org/project/cvxlab/>`_ |
   `Source code <https://github.com/cvxlab/cvxlab>`_ |
   `Issue tracker <https://github.com/cvxlab/cvxlab/issues>`_ |
   `GitHub discussions <https://github.com/cvxlab/cvxlab/discussions>`_


.. grid:: 1 1 2 2
   :gutter: 3
   :class-container: cvxlab-section-cards

   .. grid-item-card:: :octicon:`rocket;1.4em` Get Started

      Install CVXlab and build your first algebraic model.

      .. code-block:: bash

         pip install cvxlab

      - :doc:`Installation guide <installation>`
      - :doc:`Quick start <quick_start>`

   .. grid-item-card:: :octicon:`book;1.4em` Documentation

      Explore the workflow, technical reference, and practical examples.

      - :doc:`User Guide <user_guide>`
      - :doc:`API Reference <api_reference>`
      - :ref:`Tutorials <tutorials>`

   .. grid-item-card:: :octicon:`quote;1.4em` Cite CVXlab

      If you use CVXlab in your work, please cite the following paper:

      Rocco, M. V. (2026).
      `CVXlab: a Python framework for reproducible, database-centred algebraic
      modelling workflows <https://doi.org/10.1016/j.softx.2026.103297>`_.
      *SoftwareX*, **36**, 103297.


   .. grid-item-card:: :octicon:`info;1.4em` About CVXlab

      Learn about the institution supporting CVXlab and its open-source license.

      - Supporting institution: `Politecnico di Milano <https://www.polimi.it/en>`_
      - Released under the `Apache License 2.0 <http://www.apache.org/licenses/>`_


.. toctree::
  :maxdepth: 1
  :hidden:

  Installation <installation>
  Quick Start <quick_start>
  User Guide <user_guide>
  API Reference <api_reference>
  Resources <resources>
  Project <project>
