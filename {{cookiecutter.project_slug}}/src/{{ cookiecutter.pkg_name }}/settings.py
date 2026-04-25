from pydantic_settings import BaseSettings

from {{ cookiecutter.pkg_name }}.extras.settings import ServiceInfoSettings


class Settings(BaseSettings):
    env: str = "development"
    info: ServiceInfoSettings = ServiceInfoSettings()
    instrumentation_enabled: bool = False
