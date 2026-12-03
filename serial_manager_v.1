
import time
import json
import os
import tkinter as tk
from tkinter import filedialog

DATA_FILE = "series.txt"

DEFAULT_SERIES = {
    "1": {
        "name": "Series List",
        "shows": ["Breaking Bad", "Dark", "Sherlock"]
    },
    "2": {
        "name": "Watchlist",
        "shows": ["The Boys", "Severance", "Vikings"]
    },
    "3": {
        "name": "Top Series",
        "shows": ["Game of Thrones", "Chernobyl", "Mr. Robot"]
    },
    "4": {
        "name": "Telegram Channels",
        "shows": ["Channel 1", "Channel 2", "Channel 3"]
    }
}


def get_default_series():
    return {
        key: {
            "name": value["name"],
            "shows": value["shows"].copy()
        }
        for key, value in DEFAULT_SERIES.items()
    }


def save_series(data):
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        return True
    except OSError as error:
        print(f"Error saving data: {error}")
        return False


def load_series():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            valid_data = (
                isinstance(data, dict)
                and all(
                    key in data
                    and isinstance(data[key], dict)
                    and isinstance(data[key].get("name"), str)
                    and isinstance(data[key].get("shows"), list)
                    and all(
                        isinstance(item, str)
                        for item in data[key]["shows"]
                    )
                    for key in DEFAULT_SERIES
                )
            )

            if valid_data:
                return data

            print("Invalid data in series.txt. Loading defaults.")

        except (json.JSONDecodeError, OSError):
            print("Could not read series.txt. Loading defaults.")

    data = get_default_series()
    save_series(data)
    return data


# EXPORT CATEGORY TO TXT
def export_category_to_txt(category):
    filename = category["name"].strip().replace(" ", "_") + ".txt"

    root = tk.Tk()
    root.withdraw()

    file_path = filedialog.asksaveasfilename(
        title="Export Series List",
        initialfile=filename,
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    root.destroy()

    if not file_path:
        print("Export cancelled!")
        return

    shows = category["shows"]
    title = category["name"].upper()
    total = len(shows)

    width = 42

    try:
        with open(file_path, "w", encoding="utf-8") as file:

            file.write("+" + "=" * width + "+\n")
            file.write(
                "|" + title.center(width) + "|\n"
            )
            file.write("+" + "=" * width + "+\n\n")

            file.write(f"  TOTAL SERIES: {total}\n\n")

            file.write("  " + "-" * width + "\n\n")

            for index, item in enumerate(shows, start=1):
                file.write(f"  {index:02d}. {item}\n")

            file.write("\n  " + "-" * width + "\n\n")

            file.write("       Exported by Series Manager\n")

            file.write("\n" + "+" + "=" * width + "+\n")

        print("\nList exported successfully!")
        print(f"Saved to: {file_path}")

    except OSError as error:
        print(f"Error exporting list: {error}")


series = load_series()


while True:
    print("\n=== Main Menu ===")
    print("1. Series List")
    print("2. Watchlist")
    print("3. Top Series")
    print("4. Telegram Channels")
    print("5. Delete Saved File")
    print("0. Exit")

    choice = input("\nYour choice: ").strip()

    if choice == "0":
        print("Goodbye!")
        break

    # DELETE SAVED FILE
    elif choice == "5":
        print("\n=== Delete Saved File ===")

        if not os.path.exists(DATA_FILE):
            print("Saved file does not exist!")
            continue

        print(f"File: {DATA_FILE}")
        print("WARNING: All saved changes will be lost!")

        confirm = input(
            "Are you sure you want to delete it? (y/n): "
        ).strip().lower()

        if confirm == "y":
            try:
                os.remove(DATA_FILE)
                series = get_default_series()

                print("Saved file deleted successfully!")

                if save_series(series):
                    print("Lists have been reset to default values.")
                    print("A new series.txt file has been created.")
                else:
                    print("Could not recreate the saved file.")

            except OSError as error:
                print(f"Error deleting file: {error}")

        elif confirm == "n":
            print("Deletion cancelled!")

        else:
            print("Invalid choice! Deletion cancelled.")

    # SERIES LIST AND WATCHLIST
    elif choice in ["1", "2"]:
        category = series[choice]

        while True:
            print(f"\n=== {category['name']} ===")

            for index, item in enumerate(category["shows"], start=1):
                print(f"{index}. {item}")

            print("\nE. Edit Series")
            print("S. Export This List to TXT")
            print("B. Back to Main Menu")

            action = input("\nYour choice: ").strip().lower()

            if action == "b":
                break

            elif action == "s":
                export_category_to_txt(category)
                input("\nPress Enter to continue...")

            elif action == "e":
                print("\n=== Edit Menu ===")
                print("1. Add Series")
                print("2. Remove Series")
                print("3. Rename Series")
                print("4. Move Series")
                print("0. Back")

                edit_choice = input("\nYour choice: ").strip()

                if edit_choice == "0":
                    continue

                # ADD SERIES
                elif edit_choice == "1":
                    print("\n=== Add Series ===")
                    print("1. Add Single Series")
                    print("2. Add Multiple Series")

                    add_choice = input("\nYour choice: ").strip()

                    if add_choice == "1":
                        name = input("Enter series name: ").strip()

                        if not name:
                            print("Name cannot be empty!")
                            continue

                        if name in category["shows"]:
                            print("Series already exists!")
                            continue

                        print("Processing series...")
                        time.sleep(2)

                        total = len(category["shows"])

                        print(f"Current list contains {total} series.")
                        print("Enter a position to insert the series.")
                        print("Enter 0 to add it to the end.")

                        try:
                            position = int(input("Position: "))

                            if position < 0 or position > total:
                                print("Invalid position!")
                                continue

                        except ValueError:
                            print("Please enter a valid number!")
                            continue

                        print("Processing position...")
                        time.sleep(2)

                        if position == 0:
                            category["shows"].append(name)
                        else:
                            category["shows"].insert(position - 1, name)

                        if save_series(series):
                            print("Operation completed successfully!")
                        else:
                            print("Warning: Changes could not be saved!")

                    elif add_choice == "2":
                        names = input(
                            "Enter series names separated by commas: "
                        )

                        new_names = [
                            name.strip()
                            for name in names.split(",")
                            if name.strip()
                        ]

                        added = []

                        print("Processing series...")
                        time.sleep(2)

                        for name in new_names:
                            if (
                                name not in category["shows"]
                                and name not in added
                            ):
                                added.append(name)

                        category["shows"].extend(added)

                        if save_series(series):
                            print(
                                f"Operation completed successfully! "
                                f"{len(added)} series added."
                            )
                        else:
                            print("Warning: Changes could not be saved!")

                    else:
                        print("Invalid choice!")

                # REMOVE SERIES
                elif edit_choice == "2":
                    if not category["shows"]:
                        print("The list is empty!")
                        continue

                    try:
                        position = int(
                            input("Enter series number to remove: ")
                        )

                        if position < 1 or position > len(category["shows"]):
                            print("Invalid series number!")
                            continue

                    except ValueError:
                        print("Please enter a valid number!")
                        continue

                    print("Processing...")
                    time.sleep(2)

                    removed = category["shows"].pop(position - 1)

                    if save_series(series):
                        print(f"Removed: {removed}")
                        print("Operation completed successfully!")
                    else:
                        print("Warning: Changes could not be saved!")

                # RENAME SERIES
                elif edit_choice == "3":
                    if not category["shows"]:
                        print("The list is empty!")
                        continue

                    try:
                        position = int(
                            input("Enter series number to rename: ")
                        )

                        if position < 1 or position > len(category["shows"]):
                            print("Invalid series number!")
                            continue

                    except ValueError:
                        print("Please enter a valid number!")
                        continue

                    new_name = input("Enter new name: ").strip()

                    if not new_name:
                        print("Name cannot be empty!")
                        continue

                    if (
                        new_name in category["shows"]
                        and new_name != category["shows"][position - 1]
                    ):
                        print("Series already exists!")
                        continue

                    print("Processing...")
                    time.sleep(2)

                    category["shows"][position - 1] = new_name

                    if save_series(series):
                        print("Operation completed successfully!")
                    else:
                        print("Warning: Changes could not be saved!")

                # MOVE SERIES
                elif edit_choice == "4":
                    if len(category["shows"]) < 2:
                        print("Not enough series to move!")
                        continue

                    print("\n=== Move Series ===")

                    for index, item in enumerate(
                        category["shows"], start=1
                    ):
                        print(f"{index}. {item}")

                    try:
                        old_position = int(
                            input("\nEnter series number to move: ")
                        )

                        total = len(category["shows"])

                        if old_position < 1 or old_position > total:
                            print("Invalid series number!")
                            continue

                        new_position = int(
                            input("Enter destination position: ")
                        )

                        if new_position < 1 or new_position > total:
                            print("Invalid destination position!")
                            continue

                    except ValueError:
                        print("Please enter a valid number!")
                        continue

                    if old_position == new_position:
                        print("The series is already at that position!")
                        continue

                    print("Processing...")
                    time.sleep(2)

                    moved_series = category["shows"].pop(old_position - 1)

                    category["shows"].insert(
                        new_position - 1, moved_series
                    )

                    if save_series(series):
                        print(
                            f"\n'{moved_series}' moved from position "
                            f"{old_position} to position {new_position}."
                        )
                        print("Operation completed successfully!")
                    else:
                        print("Warning: Changes could not be saved!")

                    print("\n=== Updated List ===")

                    for index, item in enumerate(
                        category["shows"], start=1
                    ):
                        print(f"{index}. {item}")

                    input("\nPress Enter to continue...")

                else:
                    print("Invalid choice!")

            else:
                print("Invalid choice!")

    # TOP SERIES
    elif choice == "3":
        category = series[choice]

        print(f"\n=== {category['name']} ===")

        for item in category["shows"]:
            print(f"- {item}")

        input("\nPress Enter to return to Main Menu...")

    # TELEGRAM CHANNEL
    elif choice == "4":
        print("\n=== Telegram Channels ===")

        link = (
            "\033]8;;https://t.me/silvertv24\033\\"
            "https://t.me/silvertv24"
            "\033]8;;\033\\"
        )

        print(f"\n{link}")
        print("\nPress Enter to return to Main Menu...")

        input()

    else:
        print("Invalid choice!")
