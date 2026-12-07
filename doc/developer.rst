.. toctree::

.. _developer-guide:

===============
Developer Guide
===============

This guide describes how to get started developing for Muttr.

.. contents:: Table of Contents
   :local:


Setup Development Environment
=============================

Using Dev Containers
--------------------

The project provides a `Dev Container <https://containers.dev/>`_
configuration for use with Visual Studio Code or any compatible IDE.

**Prerequisites:**

#. Install `Docker <https://docs.docker.com/get-docker/>`_.

#. Install `Visual Studio Code <https://code.visualstudio.com/>`_.

#. Install the
   `Dev Containers extension <https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers>`_
   for VS Code.

**Setup:**

#. Open the project folder in VS Code.

#. Save the workspace by selecting **File > Save Workspace As...** and saving
   the ``.code-workspace`` file in the project root directory.

#. Use the Command Palette (``Ctrl+Shift+P``) and select
   **Dev Containers: Rebuild and Reopen in Container**. This will build the
   container image and connect to it. This may take a few minutes the first
   time.

   .. note::

      On subsequent uses, you can simply select
      **Dev Containers: Reopen in Container** which will reuse the already
      built image. Use **Rebuild and Reopen in Container** again only if the
      Dockerfile or Dev Container configuration has changed.

#. VS Code will build the development container and connect to it. This may
   take a few minutes the first time.

#. Once connected, the integrated terminal will be inside the container with
   all tools and dependencies available. A virtual environment is created at
   ``.venv`` with the package installed in editable mode and all development
   dependencies, and it is selected as the Python interpreter.

The same Dev Container is used by the continuous integration jobs. Its image
is defined in ``development/environment/Dockerfile``.

Manual Setup
------------

If not using a containerized development environment, you can set up the
project manually:

#. Install `uv <https://docs.astral.sh/uv/getting-started/installation/>`_:

   .. code-block:: sh

      curl -LsSf https://astral.sh/uv/install.sh | sh

#. Install ``tox`` and ``tox-uv``:

   .. code-block:: sh

      uv tool install tox --with tox-uv

#. Install a native toolchain to build extensions and other required tools:

   .. code-block:: sh

      sudo apt install python3-dev build-essential graphviz

#. Optionally, it is recommended to install the ``webdev`` package to run a
   development web server from a local directory:

   .. code-block:: sh

      uv tool install webdev
      webdev .tox/doc/tmp/html


Building Package
================

.. code-block:: sh

   tox -e build

Output will be available at ``dist/``.

- Source distribution: ``muttr-<version>.tar.gz``.
- Python wheel: ``muttr-<version>-py3-none-any.whl``
- Binary wheel: ``muttr-<version>-cp312-cp312-linux_x86_64.whl``

.. note::

   The tags of the binary wheel will change depending on the interpreter and
   operating system you build the binary wheel on.


Checking Code Style
===================

Code style and formatting are checked with `Ruff <https://docs.astral.sh/ruff/>`_:

.. code-block:: sh

   tox -e lint

To fix code style and formatting issues automatically execute:

.. code-block:: sh

   tox -e format


Building Documentation
======================

.. code-block:: sh

   tox -e doc

Output documentation will be available at ``.tox/doc/tmp/html``.
To view the documentation execute:

.. code-block:: sh

   webdev .tox/doc/tmp/html


Running Tests
=============

.. code-block:: sh

   tox -e test

Results will be available at ``.tox/test/tmp/``. To view the results
execute:

.. code-block:: sh

   webdev .tox/test/tmp/

- Test XML results: ``tests.xml``.
- Coverage XML results: ``coverage.xml``.
- Coverage HTML report: ``htmlcov/index.html``.
- Coverage Markdown summary: ``coverage.md``.


Continuous Integration
======================

Continuous integration runs on GitHub Actions (``.github/workflows/``), using
GitHub-hosted runners. All checks run inside the Dev Container, using the
`devcontainers/ci <https://github.com/devcontainers/ci>`_ action. Its image is
cached in the GitHub Container Registry
(``ghcr.io/<owner>/<repository>-devcontainer``), and refreshed from the
``main`` branch.

- ``ci.yml``: Lint, test, documentation and build checks for pull requests
  and the ``main`` branch.
- ``release.yml``: Publishes the package to PyPI when a
  ``v<version>`` tag is pushed.

No secrets are required. The repository needs the following settings:

#. **PyPI Trusted Publishing:** In PyPI, add a
   `trusted publisher <https://docs.pypi.org/trusted-publishers/>`_ for the
   project (a pending publisher, if the project doesn't exist yet), with
   workflow ``release.yml`` and environment ``pypi``.
