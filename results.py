# ==========================================
# CPU Scheduling Simulator
# Results Display - Pro Matplotlib Dashboard
# Animated KPI Cards + 2x2 Analytics Suite
# + Export PNG + Dark Breakdown Table
# ==========================================

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

import matplotlib
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

BG = "#070B14"
CARD_BG = "#0E1525"
CARD_BORDER = "#1E2B45"
HEADER_BG = "#162238"
ROW_ALT_BG = "#131D33"
TEXT_PRIMARY = "#F8FAFC"
TEXT_MUTED = "#8FA3BF"
GRID_COLOR = "#1E2D4A"

ACCENT_CYAN = "#22D3EE"
ACCENT_GREEN = "#34D399"
ACCENT_INDIGO = "#818CF8"
ACCENT_AMBER = "#FBBF24"
IDLE_COLOR = "#334155"

PROC_COLORS = [
    "#3B82F6", "#10B981", "#8B5CF6", "#F59E0B", "#EC4899",
    "#06B6D4", "#EF4444", "#14B8A6", "#6366F1", "#84CC16",
]


def _ease_out_cubic(t):
    return 1 - (1 - t) ** 3


def _bind_card_glow(card, accent_color):
    def on_enter(e):
        card.config(highlightbackground=accent_color)

    def on_leave(e):
        card.config(highlightbackground=CARD_BORDER)

    card.bind("<Enter>", on_enter)
    card.bind("<Leave>", on_leave)
    for child in card.winfo_children():
        child.bind("<Enter>", on_enter)
        child.bind("<Leave>", on_leave)
        for sub in child.winfo_children():
            sub.bind("<Enter>", on_enter)
            sub.bind("<Leave>", on_leave)


def _animate_counter(label, target, fmt, duration_ms=650, steps=26):
    delay = max(duration_ms // steps, 16)

    def step(i=1):
        if not label.winfo_exists():
            return
        progress = _ease_out_cubic(i / steps)
        label.config(text=fmt.format(target * progress))
        if i < steps:
            label.after(delay, lambda: step(i + 1))

    step(1)


def _make_kpi_card(parent, title, target_value, fmt, subtitle, accent_color):
    card = tk.Frame(
        parent,
        bg=CARD_BG,
        highlightthickness=1,
        highlightbackground=CARD_BORDER,
    )
    tk.Frame(card, bg=accent_color, height=3).pack(fill="x")

    body = tk.Frame(card, bg=CARD_BG, padx=16, pady=13)
    body.pack(fill="both", expand=True)

    tk.Label(
        body,
        text=title.upper(),
        font=("Segoe UI", 8, "bold"),
        bg=CARD_BG,
        fg=TEXT_MUTED,
        anchor="w",
    ).pack(fill="x")

    value_label = tk.Label(
        body,
        text=fmt.format(0),
        font=("Segoe UI", 22, "bold"),
        bg=CARD_BG,
        fg=TEXT_PRIMARY,
        anchor="w",
    )
    value_label.pack(fill="x", pady=(4, 2))

    tk.Label(
        body,
        text=subtitle,
        font=("Segoe UI", 9),
        bg=CARD_BG,
        fg=accent_color,
        anchor="w",
    ).pack(fill="x")

    _bind_card_glow(card, accent_color)
    _animate_counter(value_label, target_value, fmt)
    return card


def _style_axis(ax, title):
    ax.set_facecolor("#0A101E")
    ax.set_title(
        title,
        color=TEXT_PRIMARY,
        fontsize=10.5,
        fontweight="bold",
        loc="left",
        pad=10,
    )
    ax.tick_params(colors=TEXT_MUTED, labelsize=8)
    for spine in ("top", "right"):
        ax.spines[spine].set_visible(False)
    for spine in ("left", "bottom"):
        ax.spines[spine].set_color(GRID_COLOR)
        ax.spines[spine].set_linewidth(0.9)
    ax.grid(color=GRID_COLOR, linestyle="--", linewidth=0.6, alpha=0.75)
    ax.set_axisbelow(True)


def _build_matplotlib_dashboard(parent, results, avg_wt, avg_tat, total_time, total_burst, idle_time, cpu_util):
    card = tk.Frame(
        parent,
        bg=CARD_BG,
        highlightthickness=1,
        highlightbackground=CARD_BORDER,
    )
    card.pack(fill="x", pady=(0, 14))
    card.bind("<Enter>", lambda e: card.config(highlightbackground=ACCENT_CYAN))
    card.bind("<Leave>", lambda e: card.config(highlightbackground=CARD_BORDER))

    # Header bar with Export PNG button
    header = tk.Frame(card, bg=CARD_BG, padx=18, pady=12)
    header.pack(fill="x")

    tk.Label(
        header,
        text="Interactive Analytics Dashboard (Matplotlib)",
        font=("Segoe UI", 12, "bold"),
        bg=CARD_BG,
        fg=TEXT_PRIMARY,
    ).pack(side="left")

    fig = Figure(figsize=(11.2, 6.2), dpi=100, facecolor=CARD_BG)
    fig.subplots_adjust(left=0.06, right=0.97, top=0.91, bottom=0.09, wspace=0.22, hspace=0.36)

    def export_png():
        path = filedialog.asksaveasfilename(
            title="Save Dashboard Image",
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png"), ("PDF Document", "*.pdf")],
            initialfile="fcfs_analytics_dashboard.png",
        )
        if path:
            try:
                fig.savefig(path, dpi=220, facecolor=CARD_BG, bbox_inches="tight")
                messagebox.showinfo("Exported", f"Dashboard saved successfully:\n{path}")
            except Exception as err:
                messagebox.showerror("Export Error", str(err))

    export_btn = tk.Button(
        header,
        text="⬇  Export Chart PNG",
        bg="#162238",
        fg=ACCENT_CYAN,
        activebackground="#22324F",
        activeforeground="#FFFFFF",
        font=("Segoe UI", 9, "bold"),
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=5,
        command=export_png,
    )
    export_btn.pack(side="right")
    export_btn.bind("<Enter>", lambda e: export_btn.config(bg="#22324F"))
    export_btn.bind("<Leave>", lambda e: export_btn.config(bg="#162238"))

    tk.Frame(card, bg=CARD_BORDER, height=1).pack(fill="x")

    # Prepare data in execution order
    ordered = sorted(results, key=lambda x: x["AT"])
    pids = [p["PID"] for p in ordered]
    ats = [p["AT"] for p in ordered]
    bts = [p["BT"] for p in ordered]
    cts = [p["CT"] for p in ordered]
    tats = [p["TAT"] for p in ordered]
    wts = [p["WT"] for p in ordered]
    starts = [ct - bt for ct, bt in zip(cts, bts)]
    colors = [PROC_COLORS[i % len(PROC_COLORS)] for i in range(len(ordered))]

    x = list(range(len(pids)))

    # 2x2 axes
    ax1 = fig.add_subplot(2, 2, 1)
    ax2 = fig.add_subplot(2, 2, 2)
    ax3 = fig.add_subplot(2, 2, 3)
    ax4 = fig.add_subplot(2, 2, 4)

    canvas_widget = FigureCanvasTkAgg(fig, master=card)
    tk_canvas = canvas_widget.get_tk_widget()
    tk_canvas.configure(bg=CARD_BG, highlightthickness=0)
    tk_canvas.pack(fill="both", expand=True, padx=10, pady=10)

    def render_frame(progress):
        # 1) Waiting vs Turnaround Grouped Bars
        ax1.clear()
        _style_axis(ax1, "Waiting Time vs. Turnaround Time")
        w = 0.36
        wt_vals = [v * progress for v in wts]
        tat_vals = [v * progress for v in tats]
        bars_wt = ax1.bar([i - w / 2 for i in x], wt_vals, width=w, color=ACCENT_CYAN, label="WT", zorder=3)
        bars_tat = ax1.bar([i + w / 2 for i in x], tat_vals, width=w, color=ACCENT_GREEN, label="TAT", zorder=3)

        ax1.axhline(avg_wt, color=ACCENT_CYAN, linestyle=":", linewidth=1.1, alpha=0.8)
        ax1.axhline(avg_tat, color=ACCENT_GREEN, linestyle=":", linewidth=1.1, alpha=0.8)
        ax1.set_xticks(x)
        ax1.set_xticklabels(pids, color=TEXT_PRIMARY, fontweight="bold")
        max_y = max(max(tats, default=1), 1)
        ax1.set_ylim(0, max_y * 1.24)
        ax1.set_ylabel("Time Units", color=TEXT_MUTED, fontsize=8)

        if progress >= 0.95:
            for b, v in zip(bars_wt, wts):
                ax1.text(b.get_x() + b.get_width() / 2, v + max_y * 0.03, f"{v}", ha="center", va="bottom", color=ACCENT_CYAN, fontsize=7.5, fontweight="bold")
            for b, v in zip(bars_tat, tats):
                ax1.text(b.get_x() + b.get_width() / 2, v + max_y * 0.03, f"{v}", ha="center", va="bottom", color=ACCENT_GREEN, fontsize=7.5, fontweight="bold")

        leg1 = ax1.legend(loc="upper left", frameon=False, fontsize=8, ncol=2)
        for text in leg1.get_texts():
            text.set_color(TEXT_MUTED)

        # 2) CPU Time Share Donut Chart
        ax2.clear()
        ax2.set_facecolor(CARD_BG)
        ax2.set_title("CPU Time Share & Utilization", color=TEXT_PRIMARY, fontsize=10.5, fontweight="bold", loc="left", pad=10)
        sizes = bts + ([idle_time] if idle_time > 0 else [])
        slice_labels = pids + (["IDLE"] if idle_time > 0 else [])
        slice_colors = colors + ([IDLE_COLOR] if idle_time > 0 else [])

        wedges, texts = ax2.pie(
            sizes,
            colors=slice_colors,
            startangle=90,
            counterclock=False,
            wedgeprops=dict(width=0.38, edgecolor=CARD_BG, linewidth=2),
            labels=slice_labels,
            textprops=dict(color=TEXT_MUTED, fontsize=8, fontweight="bold"),
            labeldistance=1.14,
        )
        # Animated center utilization readout
        ax2.text(0, 0.06, f"{cpu_util * progress:.1f}%", ha="center", va="center", color=TEXT_PRIMARY, fontsize=16, fontweight="bold")
        ax2.text(0, -0.17, "CPU BUSY", ha="center", va="center", color=TEXT_MUTED, fontsize=7.5, fontweight="bold")

        # 3) Process Lifecycle Timeline (Arrival -> Wait -> Execute)
        ax3.clear()
        _style_axis(ax3, "Process Lifecycle (Waiting vs. Execution)")
        y_pos = list(range(len(pids)))

        for i in range(len(pids)):
            wait_dur = (starts[i] - ats[i]) * progress
            exec_dur = bts[i] * progress
            if wait_dur > 0:
                ax3.barh(
                    y_pos[i], wait_dur, left=ats[i],
                    height=0.52, color=ACCENT_AMBER, alpha=0.45,
                    edgecolor=ACCENT_AMBER, linewidth=0.9,
                    label="Waiting" if i == 0 else "",
                )
            ax3.barh(
                y_pos[i], exec_dur, left=starts[i],
                height=0.52, color=colors[i],
                edgecolor="#070B14", linewidth=0.8,
                label="Executing" if i == 0 else "",
            )
            ax3.scatter([ats[i]], [y_pos[i]], color=TEXT_PRIMARY, s=22, zorder=5)

        ax3.set_yticks(y_pos)
        ax3.set_yticklabels(pids, color=TEXT_PRIMARY, fontweight="bold")
        ax3.invert_yaxis()
        ax3.set_xlim(0, max(total_time * 1.08, 1))
        ax3.set_xlabel("Timeline (Time Units)", color=TEXT_MUTED, fontsize=8)
        ax3.grid(axis="y", visible=False)
        leg3 = ax3.legend(loc="lower right", frameon=False, fontsize=7.5)
        for text in leg3.get_texts():
            text.set_color(TEXT_MUTED)

        # 4) Cumulative Throughput / Completion Curve
        ax4.clear()
        _style_axis(ax4, "Cumulative Process Completion")
        curve_x = [0]
        curve_y = [0]
        for idx, ct in enumerate(cts, start=1):
            curve_x.extend([ct, ct])
            curve_y.extend([idx - 1, idx])

        # Reveal curve progressively along X
        cutoff_x = total_time * progress
        vis_x, vis_y = [], []
        for cx, cy in zip(curve_x, curve_y):
            if cx <= cutoff_x:
                vis_x.append(cx)
                vis_y.append(cy)
        if not vis_x:
            vis_x, vis_y = [0], [0]
        elif vis_x[-1] < cutoff_x:
            vis_x.append(cutoff_x)
            vis_y.append(vis_y[-1])

        ax4.fill_between(vis_x, vis_y, color=ACCENT_INDIGO, alpha=0.22)
        ax4.plot(vis_x, vis_y, color=ACCENT_INDIGO, linewidth=2.3, zorder=3)

        done_pts_x = [ct for ct in cts if ct <= cutoff_x]
        done_pts_y = [i + 1 for i, ct in enumerate(cts) if ct <= cutoff_x]
        if done_pts_x:
            ax4.scatter(done_pts_x, done_pts_y, color=ACCENT_CYAN, edgecolors=CARD_BG, s=48, zorder=5)

        ax4.set_xlim(0, max(total_time * 1.08, 1))
        ax4.set_ylim(0, len(pids) + 0.8)
        ax4.set_xlabel("Time Units", color=TEXT_MUTED, fontsize=8)
        ax4.set_ylabel("Completed Processes", color=TEXT_MUTED, fontsize=8)

        canvas_widget.draw_idle()

    def animate(step=1, steps=14):
        if not tk_canvas.winfo_exists():
            return
        render_frame(_ease_out_cubic(step / steps))
        if step < steps:
            tk_canvas.after(32, lambda: animate(step + 1, steps))

    animate(1)
    return card


def display_results(parent, results):

    container = tk.Frame(parent, bg=BG)
    container.pack(fill="x", padx=20, pady=(6, 10))

    n = len(results)
    if n > 0:
        avg_wt = sum(p["WT"] for p in results) / n
        avg_tat = sum(p["TAT"] for p in results) / n
        total_time = max(p["CT"] for p in results)
        total_burst = sum(p["BT"] for p in results)
        idle_time = max(total_time - total_burst, 0)
        cpu_util = (total_burst / total_time * 100) if total_time > 0 else 0
        throughput = (n / total_time) if total_time > 0 else 0
    else:
        avg_wt = avg_tat = total_time = total_burst = idle_time = cpu_util = throughput = 0

    # ---- KPI Cards Row ----
    kpi_row = tk.Frame(container, bg=BG)
    kpi_row.pack(fill="x", pady=(0, 14))

    for col in range(4):
        kpi_row.grid_columnconfigure(col, weight=1, uniform="kpi")

    cards = [
        ("Average Waiting Time", avg_wt, "{:.2f}", "time units", ACCENT_CYAN),
        ("Average Turnaround Time", avg_tat, "{:.2f}", "time units", ACCENT_GREEN),
        ("CPU Utilization", cpu_util, "{:.1f}%", f"{total_burst} / {total_time} busy", ACCENT_INDIGO),
        ("Throughput", throughput, "{:.2f}", "processes / unit", ACCENT_AMBER),
    ]

    for col, (title, val, fmt, sub, color) in enumerate(cards):
        pad_r = 0 if col == 3 else 12
        card = _make_kpi_card(kpi_row, title, val, fmt, sub, color)
        card.grid(row=0, column=col, sticky="nsew", padx=(0, pad_r))

    # ---- 2x2 Matplotlib Analytics Dashboard ----
    if results:
        _build_matplotlib_dashboard(
            container, results, avg_wt, avg_tat,
            total_time, total_burst, idle_time, cpu_util,
        )

    # ---- Styled Dark Breakdown Table ----
    table_card = tk.Frame(
        container,
        bg=CARD_BG,
        highlightthickness=1,
        highlightbackground=CARD_BORDER,
    )
    table_card.pack(fill="x")
    _bind_card_glow(table_card, ACCENT_CYAN)

    header_bar = tk.Frame(table_card, bg=CARD_BG, padx=18, pady=12)
    header_bar.pack(fill="x")

    tk.Label(
        header_bar,
        text="Scheduling Results Breakdown",
        font=("Segoe UI", 12, "bold"),
        bg=CARD_BG,
        fg=TEXT_PRIMARY,
    ).pack(side="left")

    tk.Label(
        header_bar,
        text=f"{n} process{'es' if n != 1 else ''}  •  Total Time: {total_time}u  •  Idle: {idle_time}u",
        font=("Segoe UI", 9),
        bg=CARD_BG,
        fg=TEXT_MUTED,
    ).pack(side="right")

    tk.Frame(table_card, bg=CARD_BORDER, height=1).pack(fill="x")

    style = ttk.Style()
    style.theme_use("clam")
    style.configure(
        "Modern.Treeview",
        background=CARD_BG,
        foreground=TEXT_PRIMARY,
        fieldbackground=CARD_BG,
        rowheight=34,
        borderwidth=0,
        font=("Segoe UI", 10),
    )
    style.configure(
        "Modern.Treeview.Heading",
        background=HEADER_BG,
        foreground=TEXT_MUTED,
        relief="flat",
        borderwidth=0,
        padding=(8, 10),
        font=("Segoe UI", 9, "bold"),
    )
    style.map(
        "Modern.Treeview",
        background=[("selected", "#1D4ED8")],
        foreground=[("selected", "#FFFFFF")],
    )
    style.map(
        "Modern.Treeview.Heading",
        background=[("active", "#22324F")],
    )

    columns = ("PID", "AT", "BT", "CT", "TAT", "WT")
    table = ttk.Treeview(
        table_card,
        columns=columns,
        show="headings",
        style="Modern.Treeview",
        height=max(len(results), 1),
    )

    headers = {
        "PID": "PROCESS",
        "AT": "ARRIVAL (AT)",
        "BT": "BURST (BT)",
        "CT": "COMPLETION (CT)",
        "TAT": "TURNAROUND (TAT)",
        "WT": "WAITING (WT)",
    }

    for col in columns:
        table.heading(col, text=headers[col])
        table.column(col, anchor="center", width=130)

    table.tag_configure("even", background=CARD_BG)
    table.tag_configure("odd", background=ROW_ALT_BG)

    for idx, p in enumerate(results):
        tag = "even" if idx % 2 == 0 else "odd"
        table.insert(
            "",
            "end",
            values=(p["PID"], p["AT"], p["BT"], p["CT"], p["TAT"], p["WT"]),
            tags=(tag,),
        )

    table.pack(fill="x", padx=14, pady=12)

    return container