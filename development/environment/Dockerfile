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


# Development environment image. Used by the Dev Container, locally and in CI.
#
# Build me with:
#
#     docker build --tag muttr-dev:latest development/environment

FROM ubuntu:24.04

ARG UV_VERSION=0.13.8

LABEL org.opencontainers.image.title="Muttr Development Environment"
LABEL org.opencontainers.image.authors="info@kuralabs.io"
LABEL org.opencontainers.image.source="https://github.com/kuralabs/muttr"

ENV DEBIAN_FRONTEND=noninteractive
ENV LANG=en_US.UTF-8


################
# BASICS       #
################

# Setup and install base system software
RUN echo "locales locales/locales_to_be_generated multiselect en_US.UTF-8 UTF-8" | debconf-set-selections \
    && echo "locales locales/default_environment_locale select en_US.UTF-8" | debconf-set-selections \
    && apt-get update \
    && apt-get --yes --no-install-recommends install \
        locales tzdata ca-certificates sudo gnupg \
        dnsutils iproute2 \
        bash-completion tar unzip curl nano vim tree git gdb \
        silversearcher-ag rsync openssh-client \
    && rm -rf /var/lib/apt/lists/*

# Disable "bracketed paste", enabled by default since bash 5.1. With it, pasted
# text is highlighted and multi-line pastes are inserted as a whole instead of
# executed line by line, and terminals or tools that don't handle it show
# stray "^[[200~" / "~" sequences or corrupt the pasted text.
RUN echo "bind 'set enable-bracketed-paste off'" >> /etc/bash.bashrc


################
# USER         #
################

# Replace the default 'ubuntu' user with the development user. Its UID/GID is
# adjusted to match the host user by the Dev Container (updateRemoteUserUID).
COPY .bashrc /tmp/.bashrc
RUN userdel --remove ubuntu || true \
    && cat /tmp/.bashrc >> /etc/skel/.bashrc \
    && rm /tmp/.bashrc \
    && useradd \
        --create-home \
        --uid 1000 \
        --user-group \
        --shell /bin/bash \
        --comment 'Muttr Development User' \
        dev \
    && echo 'dev ALL=(ALL) NOPASSWD: ALL' > /etc/sudoers.d/dev \
    && chmod 0440 /etc/sudoers.d/dev


################
# PYTHON       #
################

# Install native build tools, documentation tools and the PulseAudio client
# library, loaded by pulsectl on import
RUN apt-get update \
    && apt-get --yes --no-install-recommends install \
        build-essential graphviz libpulse0 \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN curl --fail --silent --show-error --location \
        https://astral.sh/uv/${UV_VERSION}/install.sh \
    | env UV_INSTALL_DIR=/usr/local/bin UV_NO_MODIFY_PATH=1 sh

# Install Python with uv, and use it for uv and tox environments
ENV UV_PYTHON=3.12
ENV UV_PYTHON_INSTALL_DIR=/opt/uv/python
ENV UV_PYTHON_DOWNLOADS=never
RUN UV_PYTHON_DOWNLOADS=automatic uv python install 3.12

# Install development tools
ENV UV_TOOL_DIR=/opt/uv/tools
ENV UV_TOOL_BIN_DIR=/usr/local/bin
RUN uv tool install tox --with tox-uv \
    && uv tool install ruff \
    && uv tool install webdev \
    && rm -rf /root/.cache/uv


EXPOSE 8080/tcp
