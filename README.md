# Markdown Encyclopedia

A Django learning project for creating, editing, searching, and displaying Markdown encyclopedia entries, with random-entry navigation.

## Structure

- `encyclopedia/views.py`: entry, search, create, edit, and random-page views.
- `encyclopedia/util.py`: Markdown entry storage.
- `encyclopedia/templates/`: page templates.
- `entries/`: example content.
- `wiki/settings.py`: development configuration.

## Review status

The profile review inspected the source but did not establish a tested execution environment. A dependency specification and meaningful automated tests are not yet provided. The repository currently includes a development SQLite database and generated Python bytecode.

The committed settings contain a secret key and enable debug mode. Treat this as local learning code, not a deployment configuration. Any deployed application must use a new secret supplied outside source, appropriate host/debug settings, and a review of Markdown rendering and entry input validation.

Code and history remain unchanged. Reproducible setup, configuration cleanup, tests, and attribution of any starter material are next steps before featuring this repository.
