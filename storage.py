import json

def save_data(data, file_path="repository_data.json"):
    try:
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

        print("Data saved successfully!")
        return True

    except (OSError, TypeError, ValueError) as e:
        print("Error saving data:", e)
        return False


def load_data(file_path="repository_data.json"):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)

    except (OSError, ValueError) as e:
        print("Error loading data:", e)
        return None
