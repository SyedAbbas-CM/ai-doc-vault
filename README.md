# AI Doc Vault

Local documentation mirror tooling for Claude Code, Codex, and other local AI workflows.

This repo stores:

- source manifests
- mirror/update scripts
- repo-level instructions

It does **not** need to store mirrored docs in git by default. Mirrors are rebuilt locally per machine.

## Layout

- `scripts/`
  - mirror/update scripts
- `sources/`
  - one JSON manifest per docs source
- `mirrors/`
  - local downloaded docs output

## Current sources

- `paytsoftware`
  - base URL: `https://docs.paytsoftware.com/`
  - type: `docsify`

## Quick start

From the repo root:

```bash
python3 scripts/update_docs_source.py sources/paytsoftware.json
```

This will mirror the docs into:

```text
mirrors/paytsoftware/
```

## Fresh machine setup

On any new machine:

1. Clone the repo.
2. Make sure Python 3 is installed.
3. Run the updater for the docs source you want.

Example:

```bash
git clone git@github.com:SyedAbbas-CM/ai-doc-vault.git
cd ai-doc-vault
python3 scripts/update_docs_source.py sources/paytsoftware.json
```

After that, the mirrored docs will be available locally under:

```text
mirrors/paytsoftware/
```

To re-sync later, run the same updater command again.

## Using the mirrored docs with local AI tools

Point Claude Code, Codex, or any local tooling at the mirrored markdown tree.

Example useful paths:

- `mirrors/paytsoftware/accountingsoftware/afas.md`
- `mirrors/paytsoftware/api/`
- `mirrors/paytsoftware/models/`

These are raw local markdown files, so they are easy to search, chunk, index, or attach as context.

## Why this exists

The goal is to make docs available locally and predictably for:

- offline reading
- local AI context ingestion
- reproducible mirroring across multiple devices

## Git policy

Default policy:

- commit scripts and manifests
- do not commit `mirrors/`

If you later want versioned snapshots for a specific docs set, that can be changed source-by-source.
