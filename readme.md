# :mortar_board: Website of my academic achievements

[![Makefile CI](https://github.com/surt91/portfolio/actions/workflows/main.yml/badge.svg)](https://github.com/surt91/portfolio/actions/workflows/main.yml)

Visit it at [academic.schawe.me](https://academic.schawe.me). It is hosted on GitHub Pages:
every push to `master` is built and deployed by [`main.yml`](.github/workflows/main.yml).

## :hammer_and_wrench: Setup

Ensure that [`uv`](https://docs.astral.sh/uv/) is available.

1. `git clone https://github.com/surt91/portfolio.git`
2. `cd portfolio`
3. `git submodule update --init --recursive`
4. `uv run make publish`
5. upload the static files in the `output` directory to some web server
    * [GitHub pages](https://pages.github.com/) using [`.github/workflows/main.yml`](.github/workflows/main.yml)
    * An Apache server using the [`apache-vhost.conf`](apache-vhost.conf) example

## :writing_hand: Usage

`uv run make devserver` serves the site at [localhost:8000](http://localhost:8000)
and regenerates it after every change. `uv run make` lists the other commands.

The theme and the plugins are in the submodule
[`themes/purepelican`](https://github.com/surt91/purepelican), which is shared with my [blog](https://github.com/surt91/blog).
