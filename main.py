
from scanner import scan_repository
from analyzer import analyze_repository
from storage import save_data, load_data


def main():
    data = scan_repository(".")

    print("Total files scanned:", len(data))

    data = analyze_repository(data)

    print("Code analysis completed!")

    if save_data(data):
        loaded_data = load_data()

        if loaded_data is not None:
            print("Total files loaded:", len(loaded_data))


if __name__ == "__main__":
    main()
