# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

import os
import sys
import django


# -- Path setup --------------------------------------------------------------
sys.path.insert(0, os.path.abspath(".."))

# Set Django settings module
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "news_project.settings")
django.setup()

# -- Project information -----------------------------------------------------
project = 'news_project'
copyright = '2025, Paballo Manase'
author = 'Paballo Manase'
release = '1.0.0'

# -- General configuration ---------------------------------------------------
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.viewcode',
    'sphinx.ext.napoleon',
]

templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# -- Options for HTML output -------------------------------------------------
html_theme = 'alabaster'
html_static_path = ['_static']
