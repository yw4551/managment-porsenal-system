from os import path
import json
from logger_config import logger


def read_file(file: str):
    if path.exists(file) and path.getsize(file) > 0:
        try:
            with open(file, "r", encoding="utf-8") as f:
                data = json.load(f)
            logger.info("file was copied")
            return data
        except json.JSONDecodeError:
            logger.error(f"File {file} is returning a empty dict")
            return {}
    else:
        with open(file, "w", encoding="utf-8") as f:
            f.write("{}")
        logger.warning(f"file {file} is empty or missing")
        return {}


def write_to_file(file: str, data: dict):
    with open(file, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
    logger.info(f"data was written successfully to {file}.")
