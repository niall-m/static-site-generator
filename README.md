# Static Site Generator

A small static site generator built in Python as part of the Boot.dev course. The project takes Markdown content from the `content/` directory, converts it into HTML using a custom parsing and node-rendering pipeline, applies a shared HTML template, copies static assets, and writes a complete site to the `docs/` directory for GitHub Pages deployment.

The purpose of this repo is to demonstrate the core pieces of a static site generator without relying on external site-building frameworks. It includes custom logic for parsing Markdown blocks and inline text, generating HTML pages recursively from nested content directories, copying static files like CSS and images, and supporting a configurable base path so the generated site works both locally and when hosted from a GitHub Pages repository subpath.

Live site: https://niall-m.github.io/static-site-generator/

## How it works

- `src/main.py` is the entry point for generating the site.
- `content/` contains the Markdown source files.
- `template.html` provides the shared page template.
- `static/` contains assets that are copied directly into the output site.
- `docs/` contains the generated production site served by GitHub Pages.

## Running locally

Generate the site with the default root path:

```sh
python3 src/main.py
```

Build and serve it locally with the helper script:

```sh
./main.sh
```

## Production build

Generate the GitHub Pages version of the site with the repository base path:

```sh
./build.sh
```

This writes the finished site into `docs/`, which is configured as the GitHub Pages publishing directory.

## Testing

Run the test suite with:

```sh
./test.sh
```
