import json


def load_state():
    """
    Read the contents of state.json
    and return it as a Python dictionary.
    """
    with open("state.json", "r") as file:
        return json.load(file)


def save_state(state):
    """
    Save the updated state back to state.json.
    """
    with open("state.json", "w") as file:
        json.dump(state, file, indent=4)