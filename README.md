# Management Personnel Unit System

## Data model

Soldier model - every soldier holds the following keys

- `full_name`: represents the name of the soldier(string).
- `rank`: represents the rank of the soldier(string).
- `unit`: represents the unit of the soldier(string).
- `status`: represents the status of the soldier(string).

The soldiers are stored as decenaries in the file `soldiers.json`.

## Soldier ID

- The soldier ID is generated automatic when we add a soldier by finding the max ID in the soldiers list and gives the new soldier an ID that is one more then the max.
- If the file is empty the ID will start from 1.
- The ID will be converted to a string and act as the key of the soldier. The value will be the dictionary with the info of the soldier.

## Challenges During Project

- Handling with an empty json file and I solved it by checking if the size of the file is 0 bits and if it is we will return an empty dictionary.
- Json stores every thing as strings so we had to deal with the conversion back to integers throw the project.
- Validating that the request includes all of the required fields.

## File Structure

```text
Management-personal-unit/
│
├── main.py
├── logger_config.py
├── soldiers.json
├── system.log
├── requirements.txt
├── readme.md
│
└── utils/
    ├── io.py
    └── helper.py        
```

## Installing Modules

Run the following command in to the terminal to install the modules required for this project.

```bash
pip install -r requirements.txt
```

## Running the project

Before starting to use the app run the following command in the terminal.
```bash
uvicorn main:app
```

## Play The Game

Now you can go to [https://localhost:8000/docs] and play the game.