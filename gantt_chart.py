# ==========================================
# CPU Scheduling Simulator
# Gantt Chart - Animated Playback Timeline
# ==========================================

import tkinter as tk
from tkinter import ttk

CARD_BG = "#0E1525"
CARD_BORDER = "#1E2B45"
TEXT_PRIMARY = "#F8FAFC"
TEXT_MUTED = "#8FA3BF"
IDLE_COLOR = "#263349"
IDLE_STRIPE = "#3B4C6B"
ACCENT_CYAN = "#22D3EE"
ACCENT_GREEN = "#34D399"

COLORS = [
    "#3B82F6", "#10B981", "#8B5CF6", "#F59E0B", "#EC4899",
    "#06B6D4", "#EF4444", "#14B8A6", "#6366F1", "#84CC16"
]

PAD = 28
MIN_BLOCK = 50
BAR_TOP = 28
BAR_BOTTOM = 88
CANVAS_HEIGHT = 138


def display_gantt(parent, results):

    card = tk.Frame(
        parent,
        bg=CARD_BG,
        highlightthickness=1,
        highlightbackground=CARD_BORDER,
    )
    card.pack(fill="x", padx=20, pady=(4, 28))

    def on_card_enter(e):
        card.config(highlightbackground=ACCENT_CYAN)

    def on_card_leave(e):
        card.config(highlightbackground=CARD_BORDER)

    card.bind("<Enter>", on_card_enter)
    card.bind("<Leave>", on_card_leave)

    # Header bar
    header = tk.Frame(card, bg=CARD_BG, padx=18, pady=12)
    header.pack(fill="x")

    tk.Label(
        header,
        text="CPU Execution Timeline (Live Gantt Chart)",
        font=("Segoe UI", 12, "bold"),
        bg=CARD_BG,
        fg=TEXT_PRIMARY,
    ).pack(side="left")

    replay_btn = tk.Button(
        header,
        text="↻  Replay",
        bg="#162238",
        fg=ACCENT_CYAN,
        activebackground="#22324F",
        activeforeground="#FFFFFF",
        font=("Segoe UI", 9, "bold"),
        relief="flat",
        cursor="hand2",
        padx=12,
        pady=4,
    )
    replay_btn.pack(side="right", padx=(12, 0))
    replay_btn.bind("<Enter>", lambda e: replay_btn.config(bg="#22324F"))
    replay_btn.bind("<Leave>", lambda e: replay_btn.config(bg="#162238"))

    status_label = tk.Label(
        header,
        text="Animating execution...",
        font=("Segoe UI", 9, "bold"),
        bg=CARD_BG,
        fg=ACCENT_CYAN,
    )
    status_label.pack(side="right")

    tk.Frame(card, bg=CARD_BORDER, height=1).pack(fill="x")

    if not results:
        tk.Label(
            card,
            text="No scheduling data available",
            bg=CARD_BG,
            fg=TEXT_MUTED,
            font=("Segoe UI", 10),
            pady=24,
        ).pack()
        return card

    # ---------- Build segments ----------
    ordered = sorted(results, key=lambda x: x["AT"])
    color_map = {
        p["PID"]: COLORS[i % len(COLORS)]
        for i, p in enumerate(ordered)
    }

    segments = []
    current_time = 0
    has_idle = False

    for p in ordered:
        start = max(current_time, p["AT"])
        end = start + p["BT"]

        if start > current_time:
            has_idle = True
            segments.append({
                "PID": "Idle",
                "start": current_time,
                "end": start,
                "dur": start - current_time,
            })

        segments.append({
            "PID": p["PID"],
            "start": start,
            "end": end,
            "dur": p["BT"],
            "WT": p["WT"],
            "TAT": p["TAT"],
        })
        current_time = end

    total_time = current_time
    min_duration = min(s["dur"] for s in segments)

    # ---------- Legend Strip ----------
    legend_frame = tk.Frame(card, bg=CARD_BG, padx=18, pady=10)
    legend_frame.pack(fill="x")

    for p in ordered:
        item = tk.Frame(legend_frame, bg=CARD_BG)
        item.pack(side="left", padx=(0, 14))
        tk.Frame(item, bg=color_map[p["PID"]], width=10, height=10).pack(side="left", padx=(0, 5))
        tk.Label(item, text=p["PID"], font=("Segoe UI", 9, "bold"), bg=CARD_BG, fg=TEXT_MUTED).pack(side="left")

    if has_idle:
        item = tk.Frame(legend_frame, bg=CARD_BG)
        item.pack(side="left", padx=(0, 14))
        tk.Frame(item, bg=IDLE_COLOR, width=10, height=10).pack(side="left", padx=(0, 5))
        tk.Label(item, text="IDLE", font=("Segoe UI", 9, "bold"), bg=CARD_BG, fg=TEXT_MUTED).pack(side="left")

    # ---------- Canvas + Scrollbar ----------
    canvas = tk.Canvas(card, bg=CARD_BG, height=CANVAS_HEIGHT, highlightthickness=0)
    canvas.pack(fill="x", padx=6, pady=(0, 8))

    xscroll = ttk.Scrollbar(card, orient="horizontal", command=canvas.xview)
    canvas.configure(xscrollcommand=xscroll.set)

    anim_state = {"progress": 0.0, "job": None}

    def draw(event=None):
        if not canvas.winfo_exists():
            return
        canvas.delete("all")

        canvas_width = max(canvas.winfo_width(), 200)
        available = max(canvas_width - 2 * PAD, 120)

        scale = max(available / total_time, MIN_BLOCK / min_duration)
        content_width = total_time * scale
        play_time = total_time * anim_state["progress"]

        # Base timeline track
        canvas.create_line(
            PAD, BAR_BOTTOM + 14,
            PAD + content_width, BAR_BOTTOM + 14,
            fill="#243452", width=2,
        )

        # Active progress track overlay
        play_x = PAD + play_time * scale
        canvas.create_line(
            PAD, BAR_BOTTOM + 14,
            play_x, BAR_BOTTOM + 14,
            fill=ACCENT_CYAN, width=2,
        )

        active_seg = None

        for idx, seg in enumerate(segments):
            if seg["start"] > play_time and anim_state["progress"] < 1.0:
                continue

            x1 = PAD + seg["start"] * scale
            visible_end = min(seg["end"], play_time) if anim_state["progress"] < 1.0 else seg["end"]
            x2 = PAD + visible_end * scale
            width_px = x2 - x1
            tag = f"seg_{idx}"

            if seg["start"] <= play_time < seg["end"]:
                active_seg = seg

            is_idle = seg["PID"] == "Idle"
            color = IDLE_COLOR if is_idle else color_map[seg["PID"]]

            rect_id = canvas.create_rectangle(
                x1, BAR_TOP, x2, BAR_BOTTOM,
                fill=color, outline=CARD_BG, width=2, tags=(tag,),
            )

            # Diagonal stripes for Idle segment
            if is_idle and width_px > 6:
                step = 10
                sx = x1 - (BAR_BOTTOM - BAR_TOP)
                while sx < x2:
                    lx1 = max(sx, x1 + 2)
                    ly1 = BAR_BOTTOM - 2
                    lx2 = sx + (BAR_BOTTOM - BAR_TOP)
                    if lx1 < x2 - 2:
                        rx2 = min(lx2, x2 - 2)
                        ry2 = ly1 - (rx2 - lx1)
                        if ry2 >= BAR_TOP + 2:
                            canvas.create_line(
                                lx1, ly1, rx2, ry2,
                                fill=IDLE_STRIPE, width=1, tags=(tag,),
                            )
                    sx += step
            elif width_px > 8:
                canvas.create_rectangle(
                    x1 + 2, BAR_TOP + 2, x2 - 2, BAR_TOP + 7,
                    fill="#FFFFFF", stipple="gray25", outline="", tags=(tag,),
                )

            # Centered labels
            if width_px >= 28:
                cx = (x1 + x2) / 2
                mid_y = (BAR_TOP + BAR_BOTTOM) / 2
                label_text = "IDLE" if is_idle else seg["PID"]

                if width_px >= 46:
                    canvas.create_text(
                        cx, mid_y - 8, text=label_text,
                        fill="#E2E8F0" if is_idle else "#FFFFFF",
                        font=("Segoe UI", 11, "bold"), tags=(tag,),
                    )
                    canvas.create_text(
                        cx, mid_y + 11, text=f"{seg['dur']}u",
                        fill="#CBD5E1" if is_idle else "#F1F5F9",
                        font=("Segoe UI", 8), tags=(tag,),
                    )
                else:
                    canvas.create_text(
                        cx, mid_y, text=label_text,
                        fill="#FFFFFF", font=("Segoe UI", 8, "bold"), tags=(tag,),
                    )

            # Start tick & label
            canvas.create_line(x1, BAR_BOTTOM + 8, x1, BAR_BOTTOM + 20, fill="#64748B", width=1)
            canvas.create_text(
                x1, BAR_BOTTOM + 33, text=str(seg["start"]),
                fill=TEXT_MUTED, font=("Segoe UI", 9, "bold"),
            )

            # Hover interactions
            def on_enter(e, r=rect_id, s=seg, idle=is_idle):
                canvas.itemconfig(r, outline="#FFFFFF", width=2)
                if idle:
                    status_label.config(
                        text=f"IDLE  •  {s['start']} → {s['end']}  •  Duration: {s['dur']}u",
                        fg="#CBD5E1",
                    )
                else:
                    status_label.config(
                        text=f"{s['PID']}  •  {s['start']} → {s['end']}  •  BT: {s['dur']}  •  WT: {s['WT']}  •  TAT: {s['TAT']}",
                        fg=ACCENT_CYAN,
                    )

            def on_leave(e, r=rect_id):
                canvas.itemconfig(r, outline=CARD_BG, width=2)
                if anim_state["progress"] >= 1.0:
                    status_label.config(text="✓ Complete  •  Hover any block for details", fg=ACCENT_GREEN)

            canvas.tag_bind(tag, "<Enter>", on_enter)
            canvas.tag_bind(tag, "<Leave>", on_leave)

        # Glowing playhead line during playback
        if anim_state["progress"] < 1.0:
            canvas.create_line(
                play_x, BAR_TOP - 8, play_x, BAR_BOTTOM + 20,
                fill="#FFFFFF", width=2,
            )
            canvas.create_oval(
                play_x - 4, BAR_TOP - 12, play_x + 4, BAR_TOP - 4,
                fill=ACCENT_CYAN, outline="",
            )
            if active_seg:
                lbl = "IDLE" if active_seg["PID"] == "Idle" else f"Running {active_seg['PID']}"
                status_label.config(
                    text=f"●  {lbl}  (t = {play_time:.1f} / {total_time})",
                    fg=ACCENT_CYAN,
                )
        else:
            end_x = PAD + content_width
            canvas.create_line(end_x, BAR_BOTTOM + 8, end_x, BAR_BOTTOM + 20, fill=ACCENT_CYAN, width=2)
            canvas.create_text(
                end_x, BAR_BOTTOM + 33, text=str(total_time),
                fill=ACCENT_CYAN, font=("Segoe UI", 9, "bold"),
            )

        total_width = content_width + 2 * PAD
        canvas.configure(scrollregion=(0, 0, total_width, CANVAS_HEIGHT))

        if total_width > canvas_width + 1:
            xscroll.pack(fill="x", padx=12, pady=(0, 8))
        else:
            xscroll.pack_forget()

    def start_playback():
        if anim_state["job"] is not None:
            canvas.after_cancel(anim_state["job"])
        anim_state["progress"] = 0.0
        steps = max(min(total_time * 6, 90), 42)

        def tick(i=1):
            if not canvas.winfo_exists():
                return
            anim_state["progress"] = i / steps
            draw()
            if i < steps:
                anim_state["job"] = canvas.after(20, lambda: tick(i + 1))
            else:
                anim_state["job"] = None
                status_label.config(text="✓ Complete  •  Hover any block for details", fg=ACCENT_GREEN)

        tick(1)

    replay_btn.config(command=start_playback)
    canvas.bind("<Configure>", draw)
    canvas.after(120, start_playback)

    return card