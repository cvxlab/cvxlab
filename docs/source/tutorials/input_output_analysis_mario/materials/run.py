"""Reference workflow for the input-output analysis tutorial.

Run the numbered steps individually from the directory containing this script,
filling the generated settings, coordinates, and input data between steps.
Use a separate working copy when generating a new model directory.
"""

# 0. import package
import cvxlab

# 1. Generate a NEW model directory
cvxlab.create_model_dir(
    settings_file_type="yml",  # Match model_settings_from below; alternatively "xlsx".
)

# 2. Fill model setup files.

# 3. Create the Model instance.
model = cvxlab.Model(
    log_level="debug",
    model_settings_from="yml",  # "xlsx" or "yml".
    use_existing_data=False,
    multiple_input_files=False,
    input_data_files_type="xlsx",
    detailed_validation=True,
)

# 4. Fill sets.xlsx (model coordinates).

# 5. Initialize data structures.
model.initialize_model_environment()

# 6. Import input files and initialize/refresh numerical problems.
model.refresh_database_and_initialize_problem(force_overwrite=True)

# 7. Solve the two problems sequentially for all scenarios.
model.run_model(
    solution_mode="sequential",
    sequential_solution_chain=["data_processing", "impact_analysis"],
)

# 8. Export endogenous results, replacing previously exported values.
model.load_results_to_database(force_overwrite=True)

# 9. Inspect results in model/database.db (manual or custom analysis).
