# ==========================================
# CPU Scheduling Simulator
# GUI - Animated Obsidian Dashboard
# FCFS Scheduling (Pure Tkinter / ttk)
# ==========================================

import math
import tkinter as tk
from tkinter import ttk, messagebox

from input_handler import generate_inputs, get_process_data
from fcfs import calculate_fcfs
from results import display_results
from gantt_chart import display_gantt

BG = "#070B14"
CARD_BG = "#0E1525"
CARD_BORDER = "#1E2B45"
INPUT_BG = "#080E1B"
INPUT_BORDER = "#243452"
TEXT_PRIMARY = "#F8FAFC"
TEXT_MUTED = "#8FA3BF"

BLUE = "#2563EB"
BLUE_HOVER = "#3B82F6"
GREEN = "#10B981"
GREEN_HOVER = "#34D399"
RED = "#EF4444"
RED_HOVER = "#F87171"
SLATE = "#162238"
SLATE_HOVER = "#22324F"
CYAN = "#22D3EE"
INDIGO = "#818CF8"


def _add_hover(button, normal_bg, hover_bg):
    button.bind("<Enter>", lambda e: button.config(bg=hover_bg))
    button.bind("<Leave>", lambda e: button.config(bg=normal_bg))


def _configure_dark_styles():
    style = ttk.Style()
    style.theme_use("clam")

    style.configure(
        "Vertical.TScrollbar",
        background="#1E2B45",
        troughcolor=BG,
        bordercolor=BG,
        arrowcolor=TEXT_MUTED,
        gripcount=0,
    )
    style.map("Vertical.TScrollbar", background=[("active", "#334A73")])

    style.configure(
        "Horizontal.TScrollbar",
        background="#1E2B45",
        troughcolor=CARD_BG,
        bordercolor=CARD_BG,
        arrowcolor=TEXT_MUTED,
        gripcount=0,
    )
    style.map("Horizontal.TScrollbar", background=[("active", "#334A73")])


def _build_animated_cpu_icon(parent):
    """Pure Canvas animated microprocessor graphic with pulsing core & circuit pins."""
    size = 58
    canvas = tk.Canvas(parent, width=size, height=size, bg=CARD_BG, highlightthickness=0)
    cx, cy = size / 2, size / 2
    state = {"phase": 0.0}

    def render():
        if not canvas.winfo_exists():
            return
        canvas.delete("all")
        t = state["phase"]
        pulse = (math.sin(t) + 1) / 2  # 0..1

        # Pins on all 4 sides
        for offset in (-12, -4, 4, 12):
            active = int((t * 1.8) + offset) % 4 == 0
            pin_color = CYAN if active else "#334A73"
            canvas.create_line(cx + offset, 6, cx + offset, 15, fill=pin_color, width=2)
            canvas.create_line(cx + offset, size - 15, cx + offset, size - 6, fill=pin_color, width=2)
            canvas.create_line(6, cy + offset, 15, cy + offset, fill=pin_color, width=2)
            canvas.create_line(size - 15, cy + offset, size - 6, cy + offset, fill=pin_color, width=2)

        # Chip body
        canvas.create_rectangle(14, 14, size - 14, size - 14, fill="#080E1B", outline=CYAN, width=2)

        # Inner pulsing core ring
        glow_r = 7 + pulse * 4
        canvas.create_oval(
            cx - glow_r, cy - glow_r, cx + glow_r, cy + glow_r,
            outline=INDIGO if pulse > 0.5 else CYAN, width=2,
        )
        canvas.create_oval(cx - 5, cy - 5, cx + 5, cy + 5, fill=CYAN, outline="")

        state["phase"] += 0.14
        canvas.after(55, render)

    render()
    return canvas


def _build_aurora_bar(parent):
    """Smoothly sweeping cyan-indigo-emerald gradient line under the header."""
    bar_h = 3
    canvas = tk.Canvas(parent, height=bar_h, bg="#162238", highlightthickness=0)
    canvas.pack(fill="x")
    state = {"offset": 0}

    def render():
        if not canvas.winfo_exists():
            return
        w = max(canvas.winfo_width(), 400)
        canvas.delete("all")
        span = 260
        x = state["offset"] % (w + span) - span
        # Multi-segment soft glow sweep
        canvas.create_rectangle(x, 0, x + span * 0.35, bar_h, fill="#6366F1", outline="")
        canvas.create_rectangle(x + span * 0.35, 0, x + span * 0.7, bar_h, fill="#22D3EE", outline="")
        canvas.create_rectangle(x + span * 0.7, 0, x + span, bar_h, fill="#34D399", outline="")
        state["offset"] += 6
        canvas.after(28, render)

    render()
    return canvas


def create_window():

    root = tk.Tk()
    root.title("CPU Scheduling Simulator — FCFS")
    root.geometry("1180x880")
    root.minsize(940, 680)
    root.configure(bg=BG)

    _configure_dark_styles()

    process_entries = []

    # ======================================
    # TOP HEADER BAR
    # ======================================

    header = tk.Frame(root, bg=CARD_BG, padx=26, pady=16)
    header.pack(fill="x")

    left_header = tk.Frame(header, bg=CARD_BG)
    left_header.pack(side="left")

    cpu_icon = _build_animated_cpu_icon(left_header)
    cpu_icon.pack(side="left", padx=(0, 16))

    title_group = tk.Frame(left_header, bg=CARD_BG)
    title_group.pack(side="left")

    badge_row = tk.Frame(title_group, bg=CARD_BG)
    badge_row.pack(anchor="w")

    tk.Label(
        badge_row,
        text="OS PROJECT",
        font=("Segoe UI", 8, "bold"),
        bg="#0C3559",
        fg=CYAN,
        padx=8,
        pady=2,
    ).pack(side="left")

    tk.Label(
        badge_row,
        text="  •  ANIMATED INTERACTIVE SIMULATOR",
        font=("Segoe UI", 8, "bold"),
        bg=CARD_BG,
        fg=TEXT_MUTED,
    ).pack(side="left")

    tk.Label(
        title_group,
        text="CPU Scheduling Simulator",
        font=("Segoe UI", 22, "bold"),
        bg=CARD_BG,
        fg=TEXT_PRIMARY,
    ).pack(anchor="w", pady=(3, 0))

    tk.Label(
        title_group,
        text="First Come First Served (FCFS)  —  Live Timeline, Gauge & Analytics",
        font=("Segoe UI", 10),
        bg=CARD_BG,
        fg=TEXT_MUTED,
    ).pack(anchor="w")

    # Right pulsing algorithm pill
    algo_pill = tk.Frame(
        header,
        bg="#080E1B",
        highlightthickness=1,
        highlightbackground=CYAN,
        padx=14,
        pady=8,
    )
    algo_pill.pack(side="right", anchor="center")

    dot_label = tk.Label(algo_pill, text="●", font=("Segoe UI", 10), bg="#080E1B", fg=CYAN)
    dot_label.pack(side="left", padx=(0, 6))

    tk.Label(
        algo_pill,
        text="ALGORITHM: FCFS",
        font=("Segoe UI", 9, "bold"),
        bg="#080E1B",
        fg=TEXT_PRIMARY,
    ).pack(side="left")

    # Blink/breathe animation on status dot
    def pulse_dot(on=True):
        if not dot_label.winfo_exists():
            return
        dot_label.config(fg="#34D399" if on else "#0E7490")
        dot_label.after(650, lambda: pulse_dot(not on))

    pulse_dot()

    # Sweeping aurora bar
    _build_aurora_bar(root)

    # ======================================
    # FOOTER
    # ======================================

    footer = tk.Frame(root, bg=BG, pady=8)
    footer.pack(side="bottom", fill="x")

    tk.Label(
        footer,
        text="Operating Systems Project  •  FCFS CPU Scheduling Simulator",
        bg=BG,
        fg="#64748B",
        font=("Segoe UI", 9),
    ).pack()

    # ======================================
    # SCROLLABLE CONTENT AREA
    # ======================================

    container = tk.Frame(root, bg=BG)
    container.pack(fill="both", expand=True)

    canvas = tk.Canvas(container, bg=BG, highlightthickness=0)
    scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
    canvas.configure(yscrollcommand=scrollbar.set)

    scrollbar.pack(side="right", fill="y")
    canvas.pack(side="left", fill="both", expand=True)

    main_frame = tk.Frame(canvas, bg=BG)
    SIDE_MARGIN = 18

    window_id = canvas.create_window(
        (SIDE_MARGIN, 14),
        window=main_frame,
        anchor="nw",
    )

    def on_frame_configure(event):
        canvas.configure(scrollregion=canvas.bbox("all"))

    def on_canvas_configure(event):
        canvas.itemconfig(
            window_id,
            width=max(event.width - 2 * SIDE_MARGIN, 100),
        )

    main_frame.bind("<Configure>", on_frame_configure)
    canvas.bind("<Configure>", on_canvas_configure)

    def on_mousewheel(event):
        if canvas.yview() == (0.0, 1.0):
            return
        if event.num == 4:
            canvas.yview_scroll(-1, "units")
        elif event.num == 5:
            canvas.yview_scroll(1, "units")
        else:
            canvas.yview_scroll(int(-event.delta / 120), "units")

    root.bind_all("<MouseWheel>", on_mousewheel)
    root.bind_all("<Button-4>", on_mousewheel)
    root.bind_all("<Button-5>", on_mousewheel)

    # ======================================
    # INPUT CARD
    # ======================================

    input_card = tk.Frame(
        main_frame,
        bg=CARD_BG,
        highlightthickness=1,
        highlightbackground=CARD_BORDER,
    )
    input_card.pack(fill="x", padx=20, pady=(0, 14))

    controls = tk.Frame(input_card, bg=CARD_BG, padx=20, pady=16)
    controls.pack(fill="x")

    tk.Label(
        controls,
        text="Number of Processes",
        font=("Segoe UI", 11, "bold"),
        bg=CARD_BG,
        fg=TEXT_PRIMARY,
    ).pack(side="left")

    count_entry = tk.Entry(
        controls,
        width=8,
        justify="center",
        font=("Segoe UI", 12, "bold"),
        bg=INPUT_BG,
        fg=TEXT_PRIMARY,
        insertbackground=CYAN,
        relief="flat",
        highlightthickness=1,
        highlightbackground=INPUT_BORDER,
        highlightcolor=CYAN,
    )
    count_entry.pack(side="left", padx=(12, 12), ipady=5)

    table_frame = tk.Frame(input_card, bg=CARD_BG, padx=20)
    table_frame.pack(fill="x", pady=(0, 10))

    tk.Frame(input_card, bg=CARD_BORDER, height=1).pack(fill="x")

    buttons_frame = tk.Frame(input_card, bg=CARD_BG, padx=20, pady=14)
    buttons_frame.pack(fill="x")

    # ======================================
    # RESULTS CONTAINER
    # ======================================

    results_frame = tk.Frame(main_frame, bg=BG)
    results_frame.pack(fill="both", expand=True)

    # Smooth scroll helper
    def smooth_scroll_to(target_frac, steps=18):
        start_frac = canvas.yview()[0]
        if abs(target_frac - start_frac) < 0.01:
            return

        def step(i=1):
            t = 1 - (1 - i / steps) ** 3
            canvas.yview_moveto(start_frac + (target_frac - start_frac) * t)
            if i < steps:
                canvas.after(16, lambda: step(i + 1))

        step(1)

    # ======================================
    # HANDLERS
    # ======================================

    def generate():
        nonlocal process_entries
        for widget in results_frame.winfo_children():
            widget.destroy()
        try:
            process_entries = generate_inputs(root, count_entry, table_frame)
        except ValueError as error:
            process_entries = []
            messagebox.showerror("Invalid Input", str(error))

    def load_sample():
        nonlocal process_entries
        sample_data = [(1, 5), (2, 2), (3, 3)]
        count_entry.delete(0, tk.END)
        count_entry.insert(0, str(len(sample_data)))
        generate()
        for entry, (at, bt) in zip(process_entries, sample_data):
            entry["AT"].insert(0, str(at))
            entry["BT"].insert(0, str(bt))

    def calculate():
        if not process_entries:
            messagebox.showwarning("Warning", "Please generate processes first.")
            return
        try:
            processes = get_process_data(process_entries)
            results = calculate_fcfs(processes)

            for widget in results_frame.winfo_children():
                widget.destroy()

            display_results(results_frame, results)
            display_gantt(results_frame, results)

            root.update_idletasks()
            canvas.configure(scrollregion=canvas.bbox("all"))
            # Gently glide down to reveal the animated KPI cards & chart
            canvas.after(140, lambda: smooth_scroll_to(0.32))

        except ValueError as error:
            messagebox.showerror("Input Error", str(error))
        except Exception as error:
            messagebox.showerror("Calculation Error", str(error))

    def reset():
        nonlocal process_entries
        process_entries = []
        count_entry.delete(0, tk.END)
        for widget in table_frame.winfo_children():
            widget.destroy()
        for widget in results_frame.winfo_children():
            widget.destroy()
        smooth_scroll_to(0.0)

    # ======================================
    # BUTTONS
    # ======================================

    gen_btn = tk.Button(
        controls,
        text="Generate Processes",
        bg=BLUE,
        fg="white",
        activebackground=BLUE_HOVER,
        activeforeground="white",
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        cursor="hand2",
        padx=16,
        pady=7,
        command=generate,
    )
    gen_btn.pack(side="left")
    _add_hover(gen_btn, BLUE, BLUE_HOVER)

    sample_btn = tk.Button(
        controls,
        text="✦  Load Sample",
        bg=SLATE,
        fg=CYAN,
        activebackground=SLATE_HOVER,
        activeforeground="#FFFFFF",
        font=("Segoe UI", 9, "bold"),
        relief="flat",
        cursor="hand2",
        padx=14,
        pady=7,
        command=load_sample,
    )
    sample_btn.pack(side="right")
    _add_hover(sample_btn, SLATE, SLATE_HOVER)

    calc_btn = tk.Button(
        buttons_frame,
        text="▶   RUN & ANIMATE FCFS",
        bg=GREEN,
        fg="#052E16",
        activebackground=GREEN_HOVER,
        activeforeground="#052E16",
        font=("Segoe UI", 11, "bold"),
        relief="flat",
        cursor="hand2",
        padx=24,
        pady=10,
        command=calculate,
    )
    calc_btn.pack(side="left")
    _add_hover(calc_btn, GREEN, GREEN_HOVER)

    reset_btn = tk.Button(
        buttons_frame,
        text="Reset",
        bg=RED,
        fg="white",
        activebackground=RED_HOVER,
        activeforeground="white",
        font=("Segoe UI", 11, "bold"),
        relief="flat",
        cursor="hand2",
        padx=24,
        pady=10,
        command=reset,
    )
    reset_btn.pack(side="left", padx=(12, 0))
    _add_hover(reset_btn, RED, RED_HOVER)

    root.mainloop()


if __name__ == "__main__":
    create_window()