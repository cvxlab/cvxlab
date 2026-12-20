# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

from importlib.metadata import version as pkg_version

project = 'CVXlab'
copyright = '2025-2026, Matteo V. Rocco'
author = 'Matteo V. Rocco'
github_url = "https://github.com/cvxlab/cvxlab"
pypi_url = "https://pypi.org/project/cvxlab/"

# Avoid importing the package; read version from metadata
try:
    version = pkg_version("cvxlab")
except Exception:
    version = "nd"

# Variables for rst files
rst_prolog = """
.. |author_email| replace:: matteovincenzo.rocco@polimi.it
"""

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",  # For Google or NumPy style
    "sphinx.ext.viewcode",  # Link to source code
    "sphinx.ext.mathjax",  # Add this for math rendering
    "sphinxcontrib.mermaid",  # For mermaid diagrams
    'sphinx_tabs.tabs',  # For tabbed content
    'sphinx_design',  # Homepage cards and responsive grids
    'sphinx_copybutton',  # Copy code blocks to the clipboard
    'myst_nb',  # For Jupyter Notebook support
]

source_suffix = {
    '.rst': 'restructuredtext',
    '.md': 'markdown',
}

templates_path = ['_templates']

# Do not execute notebooks during doc build
nb_execution_mode = "off"

# Mock optional/heavy deps that are not available on RTD
autodoc_mock_imports = ["gurobipy"]

# Show type hints in parameter descriptions, not in the signature line
autodoc_typehints = "description"

# Wrap long signatures: one parameter per line
maximum_signature_line_length = 80

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'pydata_sphinx_theme'
html_theme_options = {
    "logo": {
        "image_light": "CVXlab_logo_light.png",
        "image_dark": "CVXlab_logo_dark.png",
    },
    "github_url": github_url,
    "icon_links": [
        {
            "name": "PyPI",
            "url": pypi_url,
            "icon": "fa-solid fa-box",
            "type": "fontawesome",
        },
    ],
    "navigation_with_keys": True,
    "show_toc_level": 2,
    "navbar_center": ["navbar-nav"],
    "navbar_align": "content",
    "header_links_before_dropdown": 6,
    "footer_start": ["cvxlab-copyright", "sphinx-version"],
}
html_static_path = ['_static']
html_favicon = '_static/CVXlab_logo_light.png'
html_css_files = ['custom.css']
myst_enable_extensions = [
    "colon_fence",
]
exclude_patterns = [
    "tutorials/**/materials/**",
    "tutorials/input_output_analysis_mario/input_output_analysis_mario copy.rst",
]
