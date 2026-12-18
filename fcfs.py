
# ==========================================
# CPU Scheduling Simulator
# FCFS Algorithm
# Calculate CT, TAT and WT
# ==========================================

def calculate_fcfs(processes):

    # Sort processes by Arrival Time
    processes = sorted(
        processes,
        key=lambda p: p["AT"]
    )

    current_time = 0
    results = []

    for p in processes:

        # Calculate Completion Time
        start_time = max(current_time, p["AT"])

        ct = start_time + p["BT"]

        # Calculate Turnaround Time
        tat = ct - p["AT"]

        # Calculate Waiting Time
        wt = tat - p["BT"]

        results.append({
            "PID": p["PID"],
            "AT": p["AT"],
            "BT": p["BT"],
            "CT": ct,
            "TAT": tat,
            "WT": wt
        })

        current_time = ct

    return results
