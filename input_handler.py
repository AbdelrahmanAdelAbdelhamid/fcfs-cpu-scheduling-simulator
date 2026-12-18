# ==========================================
# CPU Scheduling Simulator
# Input Handler - Animated Dark UI
# Generate and Validate Processes
# ==========================================

import tkinter as tk

CARD_BG = "#0E1525"
ROW_ALT_BG = "#131D33"
ROW_HOVER_BG = "#192642"
HEADER_BG = "#162238"
INPUT_BG = "#080E1B"
INPUT_BORDER = "#243452"
INPUT_FOCUS = "#22D3EE"
TEXT_PRIMARY = "#F8FAFC"
TEXT_MUTED = "#8FA3BF"

# Shared process palette (matches Gantt chart & results)
BADGE_COLORS = [
    "#3B82F6", "#10B981", "#8B5CF6", "#F59E0B", "#EC4899",
    "#06B6D4", "#EF4444", "#14B8A6", "#6366F1", "#84CC16"
]


def _bind_row_hover(row_widgets, normal_bg, hover_bg):
    def on_enter(event):
        for w in row_widgets:
            try:
                w.config(bg=hover_bg)
            except tk.TclError:
                pass

    def on_leave(event):
        for w in row_widgets:
            try:
                w.config(bg=normal_bg)
            except tk.TclError:
                pass

    for w in row_widgets:
        w.bind("<Enter>", on_enter)
        w.bind("<Leave>", on_leave)


def generate_inputs(parent, count_entry, table_frame):

    for widget in table_frame.winfo_children():
        widget.destroy()

    try:
        count = int(count_entry.get())
        if count < 1 or count > 20:
            raise ValueError
    except ValueError:
        raise ValueError("Enter a number between 1 and 20.")

    entries = []

    headers = [
        ("PROCESS", 1),
        ("ARRIVAL TIME (AT)", 2),
        ("BURST TIME (BT)", 2),
    ]

    for col, (header, weight) in enumerate(headers):
        lbl = tk.Label(
            table_frame,
            text=header,
            font=("Segoe UI", 9, "bold"),
            bg=HEADER_BG,
            fg=TEXT_MUTED,
            pady=10,
            padx=12,
        )
        lbl.grid(
            row=0,
            column=col,
            sticky="nsew",
            padx=(0 if col == 0 else 1, 0),
            pady=(0, 4),
        )
        table_frame.grid_columnconfigure(col, weight=weight)

    for i in range(count):
        row_bg = CARD_BG if i % 2 == 0 else ROW_ALT_BG
        badge_color = BADGE_COLORS[i % len(BADGE_COLORS)]

        # Process badge cell
        pid_cell = tk.Frame(table_frame, bg=row_bg, pady=7)
        pid_cell.grid(row=i + 1, column=0, sticky="nsew")

        badge_wrap = tk.Frame(pid_cell, bg=badge_color, padx=1, pady=1)
        badge_wrap.pack(anchor="center")

        badge = tk.Label(
            badge_wrap,
            text=f"  P{i + 1}  ",
            font=("Segoe UI", 10, "bold"),
            bg=badge_color,
            fg="white",
            width=6,
            pady=3,
        )
        badge.pack()

        # Arrival Time cell
        at_cell = tk.Frame(table_frame, bg=row_bg, pady=7, padx=14)
        at_cell.grid(row=i + 1, column=1, sticky="nsew")

        arrival_entry = tk.Entry(
            at_cell,
            justify="center",
            font=("Segoe UI", 11, "bold"),
            bg=INPUT_BG,
            fg=TEXT_PRIMARY,
            insertbackground=INPUT_FOCUS,
            relief="flat",
            highlightthickness=1,
            highlightbackground=INPUT_BORDER,
            highlightcolor=INPUT_FOCUS,
        )
        arrival_entry.pack(fill="x", ipady=6)

        # Burst Time cell
        bt_cell = tk.Frame(table_frame, bg=row_bg, pady=7, padx=14)
        bt_cell.grid(row=i + 1, column=2, sticky="nsew")

        burst_entry = tk.Entry(
            bt_cell,
            justify="center",
            font=("Segoe UI", 11, "bold"),
            bg=INPUT_BG,
            fg=TEXT_PRIMARY,
            insertbackground=INPUT_FOCUS,
            relief="flat",
            highlightthickness=1,
            highlightbackground=INPUT_BORDER,
            highlightcolor=INPUT_FOCUS,
        )
        burst_entry.pack(fill="x", ipady=6)

        # Smooth row hover highlight
        _bind_row_hover([pid_cell, at_cell, bt_cell], row_bg, ROW_HOVER_BG)

        entries.append({
            "PID": f"P{i + 1}",
            "AT": arrival_entry,
            "BT": burst_entry,
        })

    return entries


def get_process_data(entries):

    processes = []

    for process in entries:
        try:
            at = int(process["AT"].get())
            bt = int(process["BT"].get())
        except ValueError:
            raise ValueError(f"Invalid values for {process['PID']}.")

        if at < 0:
            raise ValueError(f"Arrival Time of {process['PID']} cannot be negative.")

        if bt <= 0:
            raise ValueError(f"Burst Time of {process['PID']} must be greater than zero.")

        processes.append({
            "PID": process["PID"],
            "AT": at,
            "BT": bt,
        })

    return processes