# Moera Node API generator

Run the generator with [uv](https://docs.astral.sh/uv/) and Python 3.11 or newer.
The launcher creates its own `.venv` from `uv.lock` on first use.

From this directory, with the Moera documentation repository checked out
alongside `python-moeralib`, run

```sh
./py-moera-api \
    ../../moeraorg.github.io/_data/node_api.yml \
    ../../moeraorg.github.io/_data/node_api_fingerprints.yml \
    ../src/moeralib/node/
```

Paths are relative to the caller's working directory. The output directory
must exist. If omitted, it defaults to the working directory.
