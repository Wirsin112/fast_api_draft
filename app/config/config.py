import pathlib
import yaml



MAIN_PATH: pathlib.Path = pathlib.Path(__file__).parent.parent.parent.absolute()
APP_PATH: pathlib.Path = MAIN_PATH.joinpath("app")
LOG_PATH: pathlib.Path = MAIN_PATH.joinpath("logs")
RESOURCES_PATH: pathlib.Path = MAIN_PATH.joinpath("resources")
CONFIG_PATH: pathlib.Path = APP_PATH.joinpath("config")

ENV_CONFIG_FILE: pathlib.Path = CONFIG_PATH.joinpath("config.yml")
with open(ENV_CONFIG_FILE, encoding="utf-8") as f:
    data = yaml.load(f, Loader=yaml.FullLoader)

CURRENT_ENV = data["current_env"]
CONFIG = data[CURRENT_ENV]



INTEGRATOR_CONFIG = CONFIG["integrator"]
API_STR = INTEGRATOR_CONFIG["api_str"]
PROJECT_NAME = INTEGRATOR_CONFIG["project_name"]
DOCS_URL = INTEGRATOR_CONFIG["docs_url"]
print(DOCS_URL)
print(type(DOCS_URL))
OPENAPI_URL = INTEGRATOR_CONFIG["openapi_url"]
REDOC_URL = INTEGRATOR_CONFIG["redoc_url"]