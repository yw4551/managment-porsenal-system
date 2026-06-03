from fastapi import FastAPI, HTTPException, status
from utils.io import read_file, write_to_file
from utils.helper import find_soldier, validate_data
from logger_config import logger

DATA_FILE = "soldiers.json"
app = FastAPI()


@app.get("/soldiers", status_code=200)
def get_all_soldiers():
    data = read_file(DATA_FILE)
    if not data:
        logger.warning("File is empty")
        raise HTTPException(404, "No soldiers in system")
    logger.info("Data is ready to use")
    return data


@app.get("/soldiers/{id}", status_code=200)
def get_soldier(id: int):
    data = read_file(DATA_FILE)
    if find_soldier(data, id):
        logger.info(f"Solder {id} was shown")
        return data[str(id)]
    else:
        logger.warning(f"Soldier {id} not found")
        raise HTTPException(404, f"Soldier {id} not found")


@app.post("/soldiers", status_code=201)
def add_soldier(new_data: dict):
    try:
        data = read_file(DATA_FILE)

        if data:
            new_id = max(int(id) for id in data) + 1
        else:
            new_id = 1

        soldier = validate_data(new_data)
        data[str(new_id)] = soldier
        logger.info(f"Solider {new_id} was created")
        write_to_file(DATA_FILE, data)
        return {"message": f"Soldier {new_id} added successfully"}
    except ValueError as e:
        logger.error(f"Adding soldier failed {str(e)}")
        raise HTTPException(400, "Soldier not added")


@app.put("/soldiers/{id}", status_code=200)
def update_soldier(id: int, new_data: dict):
    try:
        data = read_file(DATA_FILE)
        if find_soldier(data, id):
            soldier = validate_data(new_data)
            data[str(id)] = soldier
            logger.info(f"Soldier {id} is update correctly")
            write_to_file(DATA_FILE, data)
            return {"message": f"Soldier {id} was updated successfully"}
        else:
            logger.warning(f"Soldier {id} not found")
            raise HTTPException(404, f"Soldier {id} not found")
    except ValueError as e:
        logger.error(f"Updating soldier {id} failed: {str(e)}")
        raise HTTPException(400, "Soldier was not updated")


@app.delete("/soldiers/{id}", status_code=200)
def delete(id: int):
    data = read_file(DATA_FILE)
    if find_soldier(data, id):
        data.pop(str(id))
        logger.info(f"Soldier {id} was deleted successfully")
        write_to_file(DATA_FILE, data)
        return {"message": f"Soldier {id} was deleted successfully"}
    else:
        logger.warning(f"Soldier {id} not found")
        raise HTTPException(404, f"Soldier {id} not found")
