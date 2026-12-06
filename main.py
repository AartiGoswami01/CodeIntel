
from scanner import scan_repository
from storage import save_data, load_data

data = scan_repository(".")

print("Total files scanned:", len(data))

if save_data(data):
    loaded_data = load_data()

    if loaded_data is not None:
        print("Total files loaded:", len(loaded_data))
