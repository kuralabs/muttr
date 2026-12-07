# Copyright (C) 2022-2026 KuraLabs S.R.L.
#
# Licensed under the Apache License, Version 2.0 (the "License"); you may not
# use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
# WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.  See the
# License for the specific language governing permissions and limitations under
# the License.


"""
Sphinx configuration file.
"""

from muttr import __version__ as version


########################
# Project Setup        #
########################

# Extensions to enable for this project.
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.graphviz',
    'sphinx.ext.inheritance_diagram',
    'sphinx.ext.intersphinx',
    'sphinx.ext.viewcode',
    'sphinx_copybutton',
    'sphinx_design',
    'autoapi.sphinx',
    'plantweb.directive',
]

# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# The suffix(es) of source filenames.
source_suffix = {'.rst': 'restructuredtext'}

# The root toctree document.
root_doc = 'index'


########################
# Project Information  #
########################

project = 'Muttr'
author = 'KuraLabs S.R.L'
copyright = '2022-2026, ' + author
release = version


########################
# HTML Output          #
########################

html_theme = 'furo'
html_title = f'{project} {release}'

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ['_static']
html_css_files = ['styles/custom.css']

# Add any extra paths that contain custom files (such as robots.txt or
# .htaccess) here, relative to this directory. These files are copied
# directly to the root of the documentation.
html_extra_path = []

# If not '', a 'Last updated on:' timestamp is inserted at every page bottom,
# using the given strftime format.
html_last_updated_fmt = '%Y-%m-%d'


########################
# Plugins Setup        #
########################

# autoapi configuration
autoapi_modules = {
    'muttr': None,
}

# Plantweb configuration. Diagrams are rendered by the public PlantUML server.
plantweb_defaults = {
    'use_cache': True,
    'format': 'svg',
}

# Graphviz configuration
graphviz_output_format = 'svg'

# Intersphinx configuration: refer to the Python standard library.
intersphinx_mapping = {
    'python': ('https://docs.python.org/3.12', None),
}

# Copy button configuration: don't copy prompts nor console output.
copybutton_prompt_text = r'>>> |\.\.\. |\$ '
copybutton_prompt_is_regexp = True
copybutton_only_copy_prompt_lines = False
