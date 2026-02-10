# import logging
# import os
# from logging.handlers import RotatingFileHandler
#
# from app.config.config import LOG_PATH
from app import create_app


# def set_log_config():
#     os.makedirs(LOG_PATH, exist_ok=True)
#     handler = RotatingFileHandler(
#         filename=LOG_PATH.joinpath("app.log"), mode="a+", encoding="utf-8", maxBytes=10_000_000, backupCount=10
#     )
#     log_format = "%(asctime)s - %(process)d - %(levelname)s - %(funcName)s - %(lineno)d - %(message)s"
#     logging.basicConfig(handlers=[handler], level=logging.INFO, format=log_format)
#
#
# set_log_config()

app = create_app()
