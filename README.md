# CPU Scheduling Simulator

A desktop-based CPU Scheduling Simulator developed using **Python**, **Tkinter**, and **Matplotlib**, implementing the **First Come First Served (FCFS)** scheduling algorithm with an animated dark-mode dashboard.

The application allows users to enter process information, calculate scheduling metrics, explore a 2×2 Matplotlib analytics dashboard, and visualize CPU execution through an animated Gantt Chart.

## Project Overview

This project demonstrates how the FCFS CPU scheduling algorithm works in Operating Systems. It calculates the Completion Time, Turnaround Time, and Waiting Time for each process and displays the results in a modern, interactive graphical interface.

## Features

- Dynamic process input generation (1 to 20 processes) with hover highlights.
- FCFS scheduling implementation (`fcfs.py`).
- Automatic calculation of:
  - Completion Time (CT)
  - Turnaround Time (TAT)
  - Waiting Time (WT)
- Animated KPI cards: Average WT, Average TAT, CPU Utilization, and Throughput.
- 2×2 Matplotlib Analytics Dashboard (Bar Chart, CPU Utilization Donut, Process Lifecycle Timeline, and Cumulative Completion Curve) with **Export PNG**.
- Live animated Gantt Chart playback with **Replay** button and hover tooltips.
- CPU Idle Time representation with diagonal hatching.
- Input validation, error handling, reset functionality, and one-click sample loader.
- Scrollable dark-themed graphical interface.

## Application Screenshots

### Main Interface & KPI Metrics
&lt;img src=&quot;screenshots/Screenshot%202026-12-18%20170000.png&quot; alt=&quot;Main Interface and KPI Metrics&quot; width=&quot;100%&quot; /&gt;

### Matplotlib Analytics Dashboard
&lt;img src=&quot;screenshots/Screenshot%202026-12-18%20170041.png&quot; alt=&quot;Matplotlib Analytics Dashboard&quot; width=&quot;100%&quot; /&gt;

### Process Lifecycle & Completion Curve
&lt;img src=&quot;screenshots/Screenshot%202026-12-18%20170052.png&quot; alt=&quot;Process Lifecycle and Completion Curve&quot; width=&quot;100%&quot; /&gt;

### Results Table & Animated Gantt Chart
&lt;img src=&quot;screenshots/Screenshot%202026-12-18%20170102.png&quot; alt=&quot;Results Table and Animated Gantt Chart&quot; width=&quot;100%&quot; /&gt;

## Technologies Used

- Python
- Tkinter & Tkinter ttk
- Matplotlib
- Visual Studio Code

## Project Structure

```text
fcfs-cpu-scheduling-simulator/
│
├── main.py
├── gui.py
├── input_handler.py
├── fcfs.py
├── results.py
├── gantt_chart.py
├── screenshots/
├── README.md
├── .gitignore
└── FCFS_CPU_Scheduling_Simulator_Project_Report.docx
```

## How to Run

1. Install Python.
2. Clone this repository:

```bash
git clone https://github.com/AbdelrahmanAdelAbdelhamid/fcfs-cpu-scheduling-simulator.git
```

3. Open the project directory:

```bash
cd fcfs-cpu-scheduling-simulator
```

4. Install Matplotlib:

```bash
pip install matplotlib
```

5. Run the application:

```bash
python main.py
```

## FCFS Scheduling

First Come First Served (FCFS) is a non-preemptive CPU scheduling algorithm. Processes are executed in the order of their Arrival Time.

### Scheduling Formulas

- Completion Time: `CT = Start Time + Burst Time`
- Turnaround Time: `TAT = CT - Arrival Time`
- Waiting Time: `WT = TAT - Burst Time`

## Sample Execution

| Process | AT | BT | CT | TAT | WT |
|---------|----|----|----|-----|----|
| P1 | 1 | 5 | 6 | 5 | 0 |
| P2 | 2 | 2 | 8 | 6 | 4 |
| P3 | 3 | 3 | 11 | 8 | 5 |

**Average Waiting Time:** 3.00

**Average Turnaround Time:** 6.33

## Project Team

| Name | Student ID |
|------|------------|
| Abdelrahman Adel Abdelhamid Elsayed | 240100484 |
| Hossam Ahmed Abdullah Abubakr | 240100542 |
| Anas Ismail Hassan | 240100554 |
| Abdelrahman Sultan Adly | 240100010 |
| Sayed Ammar Sayed | 240100489 |

## Academic Project

Developed as part of the **Operating Systems** course.

---

**CPU Scheduling Simulator | FCFS Algorithm**