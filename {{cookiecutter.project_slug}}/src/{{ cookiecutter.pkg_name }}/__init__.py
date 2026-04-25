import logging

from deps_parsable import containers

from {{ cookiecutter.pkg_name }}.settings import Settings

logger = logging.getLogger(__name__)


containers.config.from_pydantic(Settings())
