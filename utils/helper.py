from logger_config import logger


def find_soldier(data: dict, id: int):
    return str(id) in data


def validate_data(data: dict):
    logger.info("Validating data")
    key_list = ["full_name", "rank", "unit", "status"]
    for key in key_list:
        if not key in data:
            logger.error(f"'{key}' is missing")
            raise ValueError(f"Invalid data: Missing key {key}")

    soldier = {
        "full_name": data["full_name"],
        "rank": data["rank"],
        "unit": data["unit"],
        "status": data["status"],
    }

    logger.info("Data was validated correctly")
    return soldier
