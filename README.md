# deps-plugin-generator

This repository is created for creating new parsing plugins.


## Getting started

To start development of new project follow, please follow some steps:

- [ ] Install Cookiecutter using pip (`pip install cookiecutter`)
- [ ] Run plugin creation (`cookiecutter git+ssh://git@github.com:epam/deps-parsing-plugin-generator.git`)

## Naming instruction

- document_type - code and name of Plugin document type
- service_name - name of docker service and docker image. Requirements: can't contain space and underscore (" ", "_"), can contain hyphen ("-"), must be lowercase, can't start with "deps-".
- project_slug - project name, i.e. name of the plugin repository.
- pkg_name - name of code package, words divided by underscores. Its preferable to use suggested name.
