import json
import os
import re
import shutil
from datetime import datetime
import tkinter as tk
from tkinter import messagebox, filedialog, simpledialog
import webbrowser

DATA_FILE = "series.txt"
BACKUP_DIR = "Backups"
MAX_AUTO_BACKUPS = 10
APP_VERSION = "2.2.5"

DEFAULT_SERIES = {
    "1": {"name": "Series List", "shows": ["Breaking Bad", "Dark", "Sherlock"]},
    "2": {"name": "Watchlist", "shows": ["The Boys", "Severance", "Vikings"]},
    "3": {"name": "Top Series", "shows": ["Game of Thrones", "Chernobyl", "Mr. Robot"]},
    "4": {"name": "Telegram Channels", "shows": ["Channel 1", "Channel 2", "Channel 3"]}
}


def get_default_series():
    return {
        key: {
            "name": value["name"],
            "shows": value["shows"].copy(),
            "ratings": {}
        }
        for key, value in DEFAULT_SERIES.items()
    }


def is_valid_series_data(data):
    if not isinstance(data, dict):
        return False

    for key in DEFAULT_SERIES:
        if key not in data or not isinstance(data[key], dict):
            return False

        category = data[key]

        if not isinstance(category.get("name"), str):
            return False

        shows = category.get("shows")

        if not isinstance(shows, list) or not all(isinstance(x, str) for x in shows):
            return False

        ratings = category.get("ratings", {})

        if not isinstance(ratings, dict):
            return False

        for name, score in ratings.items():
            if (
                not isinstance(name, str)
                or isinstance(score, bool)
                or not isinstance(score, (int, float))
                or not 0 <= score <= 10
                or round(score, 2) != score
            ):
                return False

    return True


def format_rating(value):
    """Remove unnecessary trailing zeros from ratings."""
    return f"{value:.2f}".rstrip("0").rstrip(".")


def ensure_backup_folder():
    os.makedirs(BACKUP_DIR, exist_ok=True)


def create_auto_backup():
    if not os.path.isfile(DATA_FILE):
        return None

    try:
        ensure_backup_folder()

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        backup_path = os.path.join(BACKUP_DIR, f"auto_{timestamp}.json")

        shutil.copy2(DATA_FILE, backup_path)

        auto_files = sorted(
            [
                os.path.join(BACKUP_DIR, name)
                for name in os.listdir(BACKUP_DIR)
                if name.startswith("auto_") and name.endswith(".json")
            ],
            key=os.path.getmtime,
            reverse=True
        )

        for old_file in auto_files[MAX_AUTO_BACKUPS:]:
            try:
                os.remove(old_file)
            except OSError:
                pass

        return backup_path

    except OSError:
        return None


def save_series(data, make_backup=True):
    temp_file = DATA_FILE + ".tmp"

    try:
        os.makedirs(os.path.dirname(os.path.abspath(DATA_FILE)), exist_ok=True)

        if make_backup and os.path.isfile(DATA_FILE):
            if create_auto_backup() is None:
                return False

        with open(temp_file, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
            file.flush()
            os.fsync(file.fileno())

        os.replace(temp_file, DATA_FILE)
        return True

    except (OSError, TypeError, ValueError):
        try:
            if os.path.exists(temp_file):
                os.remove(temp_file)
        except OSError:
            pass

        return False


def load_series():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                data = json.load(file)

            if is_valid_series_data(data):
                for category in data.values():
                    category.setdefault("ratings", {})

                return data

        except (json.JSONDecodeError, OSError):
            pass

        try:
            ensure_backup_folder()

            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            damaged_path = os.path.join(
                BACKUP_DIR,
                f"recovery_{timestamp}.json"
            )

            shutil.copy2(DATA_FILE, damaged_path)

        except OSError:
            pass

    data = get_default_series()
    save_series(data, make_backup=False)
    return data


class SeriesManager:

    def __init__(self, root):
        self.root = root
        self.series = load_series()

        self.current_category = None
        self.selected_index = None

        self.search_var = tk.StringVar()
        self.sort_mode = "Original Order"
        self.row_widgets = {}

        self.root.title("Series Manager")
        self.root.geometry("750x650")
        self.root.configure(bg="#171923")
        self.root.resizable(False, False)

        self.bg = "#171923"
        self.panel = "#222635"
        self.blue = "#5865F2"
        self.white = "#FFFFFF"
        self.gray = "#A0A5B5"
        self.red = "#E05252"

        self.show_main_menu()

    # UI HELPERS

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def create_button(self, parent, text, command, color=None, width=22):
        return tk.Button(
            parent,
            text=text,
            command=command,
            font=("Arial", 11, "bold"),
            bg=color or self.blue,
            fg=self.white,
            activebackground="#4752C4",
            activeforeground=self.white,
            relief="flat",
            cursor="hand2",
            width=width,
            height=2
        )

    def create_title(self, text):
        tk.Label(
            self.root,
            text=text,
            font=("Arial", 23, "bold"),
            bg=self.bg,
            fg=self.white
        ).pack(pady=25)

    def save_and_refresh(self):
        if save_series(self.series):
            self.refresh_list()
            return True

        messagebox.showerror("Error", "Could not save changes!")
        return False

    # MAIN MENU

    def show_main_menu(self):
        self.current_category = None
        self.selected_index = None

        self.clear_window()
        self.create_title("SERIES MANAGER")

        tk.Label(
            self.root,
            text="Manage your favorite shows",
            font=("Arial", 11),
            bg=self.bg,
            fg=self.gray
        ).pack(pady=(0, 25))

        menu = tk.Frame(self.root, bg=self.bg)
        menu.pack()

        for text, key in [
            ("Series List", "1"),
            ("Watchlist", "2"),
            ("Top Series", "3"),
            ("Telegram Channels", "4")
        ]:
            self.create_button(
                menu,
                text,
                lambda k=key: self.open_category(k),
                width=30
            ).pack(pady=7)

        self.create_button(
            self.root,
            "Backup Manager",
            self.show_backup_manager,
            color="#287A70",
            width=30
        ).pack(pady=(15, 5))

        self.create_button(
            self.root,
            "Delete Saved File",
            self.reset_data,
            color=self.red,
            width=30
        ).pack(pady=15)

        footer = tk.Frame(self.root, bg=self.bg)
        footer.pack(side="bottom", pady=12)

        tk.Label(
            footer,
            text=f"Series Manager | Version {APP_VERSION}",
            font=("Arial", 9),
            bg=self.bg,
            fg=self.gray
        ).pack()

        tk.Label(
            footer,
            text="created by amir silver",
            font=("Arial", 9, "bold"),
            bg=self.bg,
            fg=self.blue
        ).pack(pady=(3, 0))

    # CATEGORY PAGE

    def open_category(self, key):
        self.current_category = key
        self.selected_index = None

        self.search_var.set("")
        self.sort_mode = "Original Order"

        if key == "4":
            self.show_telegram()
            return

        category = self.series[key]

        self.clear_window()
        self.create_title(category["name"])

        self.stats_label = tk.Label(
            self.root,
            text="",
            font=("Arial", 11, "bold"),
            bg=self.bg,
            fg=self.blue
        )
        self.stats_label.pack(pady=5)

        toolbar = tk.Frame(self.root, bg=self.bg)
        toolbar.pack(fill="x", padx=35, pady=(8, 5))

        search_frame = tk.Frame(
            toolbar,
            bg=self.panel,
            highlightbackground="#343B50",
            highlightthickness=1
        )
        search_frame.pack(
            side="left",
            fill="x",
            expand=True,
            padx=(0, 8)
        )

        tk.Label(
            search_frame,
            text="⌕",
            font=("Arial", 17),
            bg=self.panel,
            fg=self.gray
        ).pack(side="left", padx=(10, 5))

        self.search_entry = tk.Entry(
            search_frame,
            textvariable=self.search_var,
            font=("Arial", 11),
            bg=self.panel,
            fg=self.white,
            insertbackground=self.white,
            relief="flat",
            bd=0
        )

        self.search_entry.pack(
            side="left",
            fill="x",
            expand=True,
            ipady=10
        )

        self.search_entry.bind(
            "<KeyRelease>",
            lambda event: self.refresh_list()
        )

        self.clear_search_button = tk.Button(
            search_frame,
            text="×",
            font=("Arial", 16, "bold"),
            bg=self.panel,
            fg=self.gray,
            activebackground=self.panel,
            activeforeground=self.white,
            relief="flat",
            bd=0,
            cursor="hand2",
            command=self.clear_search
        )

        self.clear_search_button.pack(side="right", padx=8)

        self.sort_button = self.create_button(
            toolbar,
            "↕  Sort",
            self.show_sort_menu,
            color="#41485B",
            width=10
        )
        self.sort_button.pack(side="right")

        container = tk.Frame(
            self.root,
            bg=self.panel,
            highlightbackground="#343B50",
            highlightthickness=1
        )

        container.pack(
            padx=35,
            pady=12,
            fill="both",
            expand=True
        )

        scrollbar = tk.Scrollbar(container, orient="vertical")
        scrollbar.pack(side="right", fill="y")

        self.canvas = tk.Canvas(
            container,
            bg=self.panel,
            highlightthickness=0,
            yscrollcommand=scrollbar.set
        )

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.config(command=self.canvas.yview)

        self.list_frame = tk.Frame(self.canvas, bg=self.panel)

        self.canvas_window = self.canvas.create_window(
            (0, 0),
            window=self.list_frame,
            anchor="nw"
        )

        self.list_frame.bind(
            "<Configure>",
            lambda event: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

        self.canvas.bind(
            "<Configure>",
            lambda event: self.canvas.itemconfig(
                self.canvas_window,
                width=event.width
            )
        )

        self.canvas.bind_all("<MouseWheel>", self.on_mousewheel)

        buttons = tk.Frame(self.root, bg=self.bg)
        buttons.pack(pady=10)

        add_button = self.create_button(
            buttons,
            "Add",
            self.add_series
        )
        add_button.grid(row=0, column=0, padx=5, pady=5)

        remove_button = self.create_button(
            buttons,
            "Remove",
            self.remove_series,
            color=self.red
        )
        remove_button.grid(row=0, column=1, padx=5, pady=5)

        rename_button = self.create_button(
            buttons,
            "Rename",
            self.rename_series
        )
        rename_button.grid(row=0, column=2, padx=5, pady=5)

        move_button = self.create_button(
            buttons,
            "Move",
            self.move_series
        )
        move_button.grid(row=1, column=0, padx=5, pady=5)

        export_button = self.create_button(
            buttons,
            "Export TXT",
            self.export_category
        )
        export_button.grid(row=1, column=1, padx=5, pady=5)

        back_button = self.create_button(
            buttons,
            "Back",
            self.show_main_menu,
            color="#41485B"
        )
        back_button.grid(row=1, column=2, padx=5, pady=5)

        # Top Series: users can only add and remove.
        if key == "3":
            rename_button.configure(state="disabled")
            move_button.configure(state="disabled")
            export_button.configure(state="disabled")

        self.refresh_list()

    # SEARCH AND SORT

    def clear_search(self):
        self.search_var.set("")
        self.refresh_list()
        self.search_entry.focus_set()

    def show_sort_menu(self):
        sort_menu = tk.Menu(
            self.root,
            tearoff=0,
            bg="#292F40",
            fg=self.white,
            activebackground=self.blue,
            activeforeground=self.white,
            font=("Arial", 10),
            relief="flat",
            bd=0
        )

        options = [
            ("Original Order", "Original Order"),
            ("A → Z", "A-Z"),
            ("Z → A", "Z-A"),
            ("Newest First", "Newest First"),
            ("Oldest First", "Oldest First")
        ]

        for label, mode in options:
            prefix = "✓  " if self.sort_mode == mode else "    "
            sort_menu.add_command(
                label=prefix + label,
                command=lambda m=mode: self.set_sort(m)
            )

        sort_menu.tk_popup(
            self.sort_button.winfo_rootx(),
            self.sort_button.winfo_rooty() + self.sort_button.winfo_height()
        )

    def set_sort(self, mode):
        self.sort_mode = mode
        self.refresh_list()

    def get_display_items(self):
        shows = self.series[self.current_category]["shows"]
        query = self.search_var.get().strip().casefold()

        items = [
            (index, name)
            for index, name in enumerate(shows)
            if query in name.casefold()
        ]

        if self.sort_mode == "A-Z":
            items.sort(key=lambda item: item[1].casefold())

        elif self.sort_mode == "Z-A":
            items.sort(
                key=lambda item: item[1].casefold(),
                reverse=True
            )

        elif self.sort_mode == "Newest First":
            items.reverse()

        return items

    def on_mousewheel(self, event):
        if self.current_category in ["1", "2", "3"] and hasattr(self, "canvas"):
            self.canvas.yview_scroll(
                int(-1 * (event.delta / 120)),
                "units"
            )

    # RATING

    def rate_series(self, name):
        category = self.series[self.current_category]
        ratings = category.setdefault("ratings", {})
        current_rating = ratings.get(name)

        window = tk.Toplevel(self.root)
        window.title("Rate Series")
        window.geometry("350x230")
        window.configure(bg=self.bg)
        window.resizable(False, False)
        window.transient(self.root)
        window.grab_set()

        tk.Label(
            window,
            text="RATE SERIES",
            font=("Arial", 17, "bold"),
            bg=self.bg,
            fg=self.white
        ).pack(pady=(20, 8))

        tk.Label(
            window,
            text=name,
            font=("Arial", 12),
            bg=self.bg,
            fg=self.gray
        ).pack(pady=5)

        tk.Label(
            window,
            text="Enter your score (0 - 10):",
            font=("Arial", 10),
            bg=self.bg,
            fg=self.white
        ).pack(pady=(10, 5))

        rating_entry = tk.Entry(
            window,
            font=("Arial", 15, "bold"),
            justify="center",
            bg=self.panel,
            fg=self.white,
            insertbackground=self.white,
            relief="flat"
        )

        rating_entry.pack(ipady=7, padx=75, fill="x")

        if current_rating is not None:
            rating_entry.insert(0, format_rating(current_rating))

        rating_entry.focus_set()

        def save_rating():
            value = rating_entry.get().strip()

            if not re.fullmatch(
                r"(?:10(?:\.0{1,2})?|[0-9](?:\.\d{1,2})?)",
                value
            ):
                messagebox.showerror(
                    "Invalid Rating",
                    "Enter a score from 0 to 10\nwith a maximum of 2 decimal places.",
                    parent=window
                )
                return

            old_rating = ratings.get(name)
            ratings[name] = float(value)

            if save_series(self.series):
                window.destroy()
                self.refresh_list()

            else:
                if old_rating is None:
                    ratings.pop(name, None)
                else:
                    ratings[name] = old_rating

                messagebox.showerror(
                    "Error",
                    "Could not save the rating!",
                    parent=window
                )

        def remove_rating():
            if name not in ratings:
                messagebox.showinfo(
                    "Rating",
                    "This series has no rating yet.",
                    parent=window
                )
                return

            if not messagebox.askyesno(
                "Remove Rating",
                "Remove this rating?",
                parent=window
            ):
                return

            old_rating = ratings.pop(name)

            if save_series(self.series):
                window.destroy()
                self.refresh_list()

            else:
                ratings[name] = old_rating

                messagebox.showerror(
                    "Error",
                    "Could not remove the rating!",
                    parent=window
                )

        buttons = tk.Frame(window, bg=self.bg)
        buttons.pack(pady=15)

        self.create_button(
            buttons,
            "Save",
            save_rating,
            color="#287A70",
            width=12
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "Remove",
            remove_rating,
            color=self.red,
            width=12
        ).pack(side="left", padx=5)

        rating_entry.bind(
            "<Return>",
            lambda event: save_rating()
        )

    # LIST DISPLAY

    def refresh_list(self):
        if not hasattr(self, "list_frame"):
            return

        for widget in self.list_frame.winfo_children():
            widget.destroy()

        self.row_widgets = {}

        category = self.series[self.current_category]
        shows = category["shows"]
        ratings = category.setdefault("ratings", {})

        self.stats_label.config(
            text=f"TOTAL SERIES     |     {len(shows)}"
        )

        self.selected_index = None
        items = self.get_display_items()

        if not items:
            message = (
                "No results found"
                if self.search_var.get().strip()
                else "No series available"
            )

            tk.Label(
                self.list_frame,
                text=message,
                font=("Arial", 13),
                bg=self.panel,
                fg=self.gray
            ).pack(pady=35)

            self.canvas.yview_moveto(0)
            return

        for display_index, (original_index, name) in enumerate(items, start=1):

            row = tk.Frame(
                self.list_frame,
                bg="#292F40",
                height=48,
                cursor="hand2"
            )

            row.pack(fill="x", padx=10, pady=4)
            row.pack_propagate(False)

            self.row_widgets[original_index] = row

            number = tk.Label(
                row,
                text=f"{display_index:02d}",
                font=("Arial", 11, "bold"),
                bg="#292F40",
                fg=self.blue,
                width=5
            )

            number.pack(side="left", padx=(8, 0))

            title = tk.Label(
                row,
                text=name,
                font=("Arial", 11),
                bg="#292F40",
                fg=self.white,
                anchor="w"
            )

            title.pack(side="left", fill="both", expand=True)

            rating = ratings.get(name)

            rating_text = (
                f"★ {format_rating(rating)}/10"
                if rating is not None
                else "Rate"
            )

            rating_button = tk.Button(
                row,
                text=rating_text,
                command=lambda n=name: self.rate_series(n),
                font=("Arial", 9, "bold"),
                bg="#41485B",
                fg="#F5C542" if rating is not None else self.white,
                activebackground="#5865F2",
                activeforeground=self.white,
                relief="flat",
                cursor="hand2",
                width=12
            )

            rating_button.pack(side="right", padx=10, pady=6)

            def select_row(event, i=original_index):
                if self.selected_index is not None:
                    self.update_row_color(
                        self.selected_index,
                        "#292F40"
                    )

                self.selected_index = i
                self.update_row_color(i, "#394B78")

            for widget in (row, number, title):
                widget.bind("<Button-1>", select_row)

            def hover(event, r=row, i=original_index):
                if self.selected_index != i:
                    self.update_single_row_color(r, "#343C52")

            def leave(event, r=row, i=original_index):
                if self.selected_index != i:
                    self.update_single_row_color(r, "#292F40")

            for widget in (row, number, title):
                widget.bind("<Enter>", hover)
                widget.bind("<Leave>", leave)

        self.canvas.yview_moveto(0)

    # ROW COLORS AND SELECTION

    def update_single_row_color(self, row, color):
        row.configure(bg=color)

        for widget in row.winfo_children():
            if not isinstance(widget, tk.Button):
                widget.configure(bg=color)

    def update_row_color(self, index, color):
        row = self.row_widgets.get(index)

        if row:
            self.update_single_row_color(row, color)

    def get_selected(self):
        if self.selected_index is None:
            messagebox.showwarning(
                "Selection",
                "Please select a series first!"
            )
            return None

        return self.selected_index

    # ADD SERIES

    def add_series(self):
        category = self.series[self.current_category]

        # Special Add System for Top Series
        if self.current_category == "3":
            self.add_top_series()
            return

        choice = messagebox.askyesnocancel(
            "Add Series",
            "Yes: Add single series\nNo: Add multiple series"
        )

        if choice is None:
            return

        if choice:
            name = simpledialog.askstring(
                "Add Series",
                "Enter series name:",
                parent=self.root
            )

            if name is None:
                return

            name = name.strip()

            if not name:
                messagebox.showerror(
                    "Error",
                    "Name cannot be empty!"
                )
                return

            if name in category["shows"]:
                messagebox.showerror(
                    "Error",
                    "Series already exists!"
                )
                return

            position = simpledialog.askinteger(
                "Position",
                "Enter position (0 = End):",
                parent=self.root,
                minvalue=0,
                maxvalue=len(category["shows"])
            )

            if position is None:
                return

            if position == 0:
                category["shows"].append(name)
            else:
                category["shows"].insert(position - 1, name)

            if self.save_and_refresh():
                messagebox.showinfo(
                    "Success",
                    "Series added successfully!"
                )

        else:
            names = simpledialog.askstring(
                "Add Multiple Series",
                "Enter names separated by commas:",
                parent=self.root
            )

            if names is None:
                return

            new_names = [
                name.strip()
                for name in names.split(",")
                if name.strip()
            ]

            added = []

            for name in new_names:
                if name not in category["shows"] and name not in added:
                    added.append(name)

            category["shows"].extend(added)

            if self.save_and_refresh():
                messagebox.showinfo(
                    "Success",
                    f"{len(added)} series added successfully!"
                )

    # TOP SERIES ADD SYSTEM

    def add_top_series(self):
        available_shows = self.series["1"]["shows"]
        top_shows = self.series["3"]["shows"]

        # Only show series that are not already in Top Series.
        available = [
            name
            for name in available_shows
            if name.casefold() not in {
                item.casefold() for item in top_shows
            }
        ]

        if not available:
            messagebox.showinfo(
                "Top Series",
                "There are no more available series in Series List."
            )
            return

        window = tk.Toplevel(self.root)
        window.title("Add to Top Series")
        window.geometry("430x500")
        window.configure(bg=self.bg)
        window.resizable(False, False)
        window.transient(self.root)
        window.grab_set()

        tk.Label(
            window,
            text="ADD TO TOP SERIES",
            font=("Arial", 17, "bold"),
            bg=self.bg,
            fg=self.white
        ).pack(pady=(20, 8))

        tk.Label(
            window,
            text="Select series from your Series List",
            font=("Arial", 10),
            bg=self.bg,
            fg=self.gray
        ).pack(pady=(0, 15))

        list_container = tk.Frame(window, bg=self.panel)
        list_container.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=5
        )

        scrollbar = tk.Scrollbar(list_container)
        scrollbar.pack(side="right", fill="y")

        show_list = tk.Listbox(
            list_container,
            selectmode=tk.EXTENDED,
            font=("Arial", 11),
            bg=self.panel,
            fg=self.white,
            selectbackground=self.blue,
            selectforeground=self.white,
            relief="flat",
            activestyle="none",
            yscrollcommand=scrollbar.set
        )

        show_list.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8,
            pady=8
        )

        scrollbar.config(command=show_list.yview)

        for name in available:
            show_list.insert(tk.END, name)

        def confirm_add():
            selected = show_list.curselection()

            if not selected:
                messagebox.showwarning(
                    "Selection",
                    "Please select at least one series.",
                    parent=window
                )
                return

            added = []

            for index in selected:
                name = available[index]

                if name not in top_shows and name not in added:
                    added.append(name)

            if not added:
                messagebox.showinfo(
                    "Top Series",
                    "No new series were selected.",
                    parent=window
                )
                return

            old_shows = top_shows.copy()
            top_shows.extend(added)

            if save_series(self.series):
                window.destroy()
                self.refresh_list()

                messagebox.showinfo(
                    "Success",
                    f"{len(added)} series added to Top Series!"
                )

            else:
                top_shows[:] = old_shows

                messagebox.showerror(
                    "Error",
                    "Could not save changes!",
                    parent=window
                )

        buttons = tk.Frame(window, bg=self.bg)
        buttons.pack(pady=15)

        self.create_button(
            buttons,
            "Add Selected",
            confirm_add,
            color="#287A70",
            width=16
        ).pack(side="left", padx=5)

        self.create_button(
            buttons,
            "Cancel",
            window.destroy,
            color="#41485B",
            width=12
        ).pack(side="left", padx=5)

        show_list.bind(
            "<Double-Button-1>",
            lambda event: confirm_add()
        )

    # REMOVE SERIES

    def remove_series(self):
        position = self.get_selected()

        if position is None:
            return

        category = self.series[self.current_category]
        name = category["shows"][position]

        if messagebox.askyesno(
            "Remove Series",
            f"Are you sure you want to remove:\n\n{name}?"
        ):
            old_shows = category["shows"].copy()
            old_ratings = category.setdefault("ratings", {}).copy()

            category["shows"].pop(position)
            category["ratings"].pop(name, None)

            if self.save_and_refresh():
                messagebox.showinfo(
                    "Success",
                    f"{name} removed successfully!"
                )

            else:
                category["shows"] = old_shows
                category["ratings"] = old_ratings
                self.refresh_list()

    # RENAME SERIES

    def rename_series(self):
        position = self.get_selected()

        if position is None:
            return

        category = self.series[self.current_category]
        old_name = category["shows"][position]

        new_name = simpledialog.askstring(
            "Rename Series",
            "Enter new name:",
            initialvalue=old_name,
            parent=self.root
        )

        if new_name is None:
            return

        new_name = new_name.strip()

        if not new_name:
            messagebox.showerror(
                "Error",
                "Name cannot be empty!"
            )
            return

        if new_name in category["shows"] and new_name != old_name:
            messagebox.showerror(
                "Error",
                "Series already exists!"
            )
            return

        old_shows = category["shows"].copy()
        old_ratings = category.setdefault("ratings", {}).copy()

        category["shows"][position] = new_name

        if old_name in category["ratings"]:
            category["ratings"][new_name] = category["ratings"].pop(old_name)

        if self.save_and_refresh():
            messagebox.showinfo(
                "Success",
                "Series renamed successfully!"
            )
        else:
            category["shows"] = old_shows
            category["ratings"] = old_ratings
            self.refresh_list()

    # MOVE SERIES

    def move_series(self):
        position = self.get_selected()

        if position is None:
            return

        category = self.series[self.current_category]
        total = len(category["shows"])

        if total < 2:
            messagebox.showwarning(
                "Move Series",
                "Not enough series to move!"
            )
            return

        old_position = position + 1

        new_position = simpledialog.askinteger(
            "Move Series",
            f"Enter destination position (1-{total}):",
            parent=self.root,
            minvalue=1,
            maxvalue=total
        )

        if new_position is None:
            return

        if old_position == new_position:
            messagebox.showinfo(
                "Move Series",
                "The series is already at that position!"
            )
            return

        old_shows = category["shows"].copy()

        moved = category["shows"].pop(position)
        category["shows"].insert(new_position - 1, moved)

        if self.save_and_refresh():
            self.selected_index = new_position - 1
            self.update_row_color(
                self.selected_index,
                "#394B78"
            )

            messagebox.showinfo(
                "Success",
                f"{moved} moved to position {new_position}!"
            )

        else:
            category["shows"] = old_shows
            self.refresh_list()

    # EXPORT TXT

    def export_category(self):
        category = self.series[self.current_category]

        filename = category["name"].strip().replace(" ", "_") + ".txt"

        file_path = filedialog.asksaveasfilename(
            parent=self.root,
            title="Export Series List",
            initialfile=filename,
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )

        if not file_path:
            return

        shows = category["shows"]
        ratings = category.get("ratings", {})
        title = category["name"].upper()
        width = 42

        try:
            with open(file_path, "w", encoding="utf-8") as file:
                file.write("+" + "=" * width + "+\n")
                file.write("|" + title.center(width) + "|\n")
                file.write("+" + "=" * width + "+\n\n")

                file.write(f"  TOTAL SERIES: {len(shows)}\n\n")
                file.write("  " + "-" * width + "\n\n")

                for index, item in enumerate(shows, start=1):
                    score = ratings.get(item)

                    suffix = (
                        f"  |  Rating: {format_rating(score)}/10"
                        if score is not None
                        else ""
                    )

                    file.write(
                        f"  {index:02d}. {item}{suffix}\n"
                    )

                file.write("\n  " + "-" * width + "\n\n")
                file.write("       Exported by Series Manager\n")
                file.write("\n+" + "=" * width + "+\n")

            messagebox.showinfo(
                "Export Successful",
                f"List exported successfully!\n\n{file_path}"
            )

        except OSError as error:
            messagebox.showerror(
                "Export Error",
                str(error)
            )

    # BACKUP MANAGER

    def get_backup_files(self):
        ensure_backup_folder()

        files = []

        for filename in os.listdir(BACKUP_DIR):
            if filename.lower().endswith(".json"):
                path = os.path.join(BACKUP_DIR, filename)

                if os.path.isfile(path):
                    files.append(path)

        return sorted(
            files,
            key=os.path.getmtime,
            reverse=True
        )

    def show_backup_manager(self):
        window = tk.Toplevel(self.root)
        window.title("Backup Manager")
        window.geometry("650x500")
        window.configure(bg=self.bg)
        window.resizable(False, False)
        window.transient(self.root)
        window.grab_set()

        tk.Label(
            window,
            text="BACKUP MANAGER",
            font=("Arial", 20, "bold"),
            bg=self.bg,
            fg=self.white
        ).pack(pady=(18, 5))

        tk.Label(
            window,
            text="Automatic backups keep the last 10 versions.",
            font=("Arial", 10),
            bg=self.bg,
            fg=self.gray
        ).pack(pady=(0, 12))

        list_frame = tk.Frame(window, bg=self.panel)
        list_frame.pack(
            fill="both",
            expand=True,
            padx=22,
            pady=8
        )

        scrollbar = tk.Scrollbar(list_frame)
        scrollbar.pack(side="right", fill="y")

        backup_list = tk.Listbox(
            list_frame,
            font=("Consolas", 10),
            bg=self.panel,
            fg=self.white,
            selectbackground=self.blue,
            selectforeground=self.white,
            relief="flat",
            activestyle="none",
            yscrollcommand=scrollbar.set
        )

        backup_list.pack(
            side="left",
            fill="both",
            expand=True,
            padx=8,
            pady=8
        )

        scrollbar.config(command=backup_list.yview)

        paths = []

        def refresh_backups():
            nonlocal paths

            backup_list.delete(0, tk.END)
            paths = self.get_backup_files()

            for path in paths:
                filename = os.path.basename(path)

                modified = datetime.fromtimestamp(
                    os.path.getmtime(path)
                ).strftime("%Y-%m-%d  %H:%M:%S")

                backup_list.insert(
                    tk.END,
                    f"{filename}     |     {modified}"
                )

            if not paths:
                backup_list.insert(
                    tk.END,
                    "No backups available yet."
                )

        def selected_backup():
            selection = backup_list.curselection()

            if not selection or selection[0] >= len(paths):
                messagebox.showwarning(
                    "Backup Manager",
                    "Please select a backup first!",
                    parent=window
                )
                return None

            return paths[selection[0]]

        def verify_backup(path, show_message=True):
            try:
                with open(path, "r", encoding="utf-8") as file:
                    data = json.load(file)

                valid = is_valid_series_data(data)

                if show_message:
                    if valid:
                        messagebox.showinfo(
                            "Backup Verification",
                            "Backup is valid and ready to restore.",
                            parent=window
                        )
                    else:
                        messagebox.showerror(
                            "Backup Verification",
                            "This backup has an invalid data structure.",
                            parent=window
                        )

                return data if valid else None

            except (OSError, json.JSONDecodeError):
                if show_message:
                    messagebox.showerror(
                        "Backup Verification",
                        "Could not read this backup. It may be damaged.",
                        parent=window
                    )

                return None

        def create_manual_backup():
            if not os.path.isfile(DATA_FILE):
                messagebox.showwarning(
                    "Create Backup",
                    "The main data file does not exist yet.",
                    parent=window
                )
                return

            suggested = (
                "series_backup_"
                + datetime.now().strftime("%Y%m%d_%H%M%S")
                + ".json"
            )

            destination = filedialog.asksaveasfilename(
                parent=window,
                title="Save Manual Backup",
                initialdir=os.path.abspath(BACKUP_DIR),
                initialfile=suggested,
                defaultextension=".json",
                filetypes=[("JSON Backup", "*.json")]
            )

            if not destination:
                return

            try:
                with open(DATA_FILE, "r", encoding="utf-8") as source:
                    current_data = json.load(source)

                if not is_valid_series_data(current_data):
                    raise ValueError(
                        "The current data file is invalid."
                    )

                with open(destination, "w", encoding="utf-8") as target:
                    json.dump(
                        current_data,
                        target,
                        ensure_ascii=False,
                        indent=4
                    )

                messagebox.showinfo(
                    "Backup Created",
                    f"Manual backup saved successfully!\n\n{destination}",
                    parent=window
                )

                refresh_backups()

            except (OSError, json.JSONDecodeError, ValueError) as error:
                messagebox.showerror(
                    "Backup Error",
                    str(error),
                    parent=window
                )

        def restore_path(path):
            restored_data = verify_backup(
                path,
                show_message=False
            )

            if restored_data is None:
                messagebox.showerror(
                    "Restore Error",
                    "This backup is damaged or invalid.",
                    parent=window
                )
                return

            for category in restored_data.values():
                category.setdefault("ratings", {})

            if not messagebox.askyesno(
                "Confirm Restore",
                "Restore this backup?\n\n"
                "Your current data will first be saved as an automatic backup.",
                parent=window
            ):
                return

            if not save_series(restored_data, make_backup=True):
                messagebox.showerror(
                    "Restore Error",
                    "Could not safely save the restored data. "
                    "Your current data was not replaced.",
                    parent=window
                )
                return

            self.series = restored_data

            messagebox.showinfo(
                "Restore Complete",
                "Backup restored successfully!",
                parent=window
            )

            window.destroy()
            self.show_main_menu()

        def restore_selected():
            path = selected_backup()

            if path:
                restore_path(path)

        def verify_selected():
            path = selected_backup()

            if path:
                verify_backup(path, show_message=True)

        def import_backup():
            path = filedialog.askopenfilename(
                parent=window,
                title="Select Backup File",
                filetypes=[
                    ("JSON Backup", "*.json"),
                    ("All Files", "*.*")
                ]
            )

            if path:
                restore_path(path)

        def delete_selected():
            path = selected_backup()

            if not path:
                return

            if not messagebox.askyesno(
                "Delete Backup",
                f"Permanently delete this backup?\n\n"
                f"{os.path.basename(path)}",
                parent=window
            ):
                return

            try:
                os.remove(path)
                refresh_backups()

            except OSError as error:
                messagebox.showerror(
                    "Delete Error",
                    str(error),
                    parent=window
                )

        button_frame = tk.Frame(window, bg=self.bg)
        button_frame.pack(pady=10)

        self.create_button(
            button_frame,
            "Create Manual Backup",
            create_manual_backup,
            color="#287A70",
            width=22
        ).grid(row=0, column=0, padx=5, pady=5)

        self.create_button(
            button_frame,
            "Restore Selected",
            restore_selected,
            width=18
        ).grid(row=0, column=1, padx=5, pady=5)

        self.create_button(
            button_frame,
            "Verify",
            verify_selected,
            color="#41485B",
            width=12
        ).grid(row=0, column=2, padx=5, pady=5)

        self.create_button(
            button_frame,
            "Import Backup",
            import_backup,
            color="#41485B",
            width=16
        ).grid(row=1, column=0, padx=5, pady=5)

        self.create_button(
            button_frame,
            "Delete Selected",
            delete_selected,
            color=self.red,
            width=18
        ).grid(row=1, column=1, padx=5, pady=5)

        self.create_button(
            button_frame,
            "Close",
            window.destroy,
            color="#41485B",
            width=12
        ).grid(row=1, column=2, padx=5, pady=5)

        refresh_backups()

    # RESET DATA

    def reset_data(self):
        confirm = messagebox.askyesno(
            "Delete Saved File",
            "WARNING!\n\n"
            "All saved changes will be lost.\n\n"
            "Do you want to reset all lists?"
        )

        if not confirm:
            return

        try:
            new_data = get_default_series()

            if save_series(new_data, make_backup=True):
                self.series = new_data

                messagebox.showinfo(
                    "Success",
                    "All lists have been reset!\n"
                    "A backup of the previous data was kept."
                )

                self.show_main_menu()

            else:
                messagebox.showerror(
                    "Error",
                    "Could not safely save the reset data. "
                    "Your previous file was not replaced."
                )

        except OSError as error:
            messagebox.showerror(
                "Error",
                str(error)
            )

    # TELEGRAM

    def show_telegram(self):
        self.clear_window()
        self.create_title("TELEGRAM CHANNELS")

        tk.Label(
            self.root,
            text="Visit our Telegram channel",
            font=("Arial", 12),
            bg=self.bg,
            fg=self.gray
        ).pack(pady=25)

        self.create_button(
            self.root,
            "Open Telegram Channel",
            lambda: webbrowser.open("https://t.me/silvertv24"),
            width=30
        ).pack(pady=20)

        self.create_button(
            self.root,
            "Back",
            self.show_main_menu,
            color="#41485B",
            width=30
        ).pack(pady=10)


# RUN APPLICATION

if __name__ == "__main__":
    root = tk.Tk()
    app = SeriesManager(root)
    root.mainloop()
    