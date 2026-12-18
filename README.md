
# CPU Scheduling Simulator

A desktop-based CPU Scheduling Simulator developed using **Python** and **Tkinter**, implementing the **First Come First Served (FCFS)** scheduling algorithm.

The application allows users to enter process information, calculate scheduling metrics, and visualize CPU execution through an interactive Gantt Chart.

## Project Overview

This project demonstrates how the FCFS CPU scheduling algorithm works in Operating Systems. It calculates the Completion Time, Turnaround Time, and Waiting Time for each process and displays the results in a graphical interface.

## Features

- Dynamic process input generation.
- FCFS scheduling implementation.
- Automatic calculation of:
  - Completion Time (CT)
  - Turnaround Time (TAT)
  - Waiting Time (WT)
- Average Waiting Time and Average Turnaround Time.
- Gantt Chart visualization.
- CPU Idle Time representation.
- Input validation and error handling.
- Reset functionality.
- Scrollable graphical interface.

- ## Application Screenshots

## Application Screenshots

### Main Interface
[screenshots/Screenshot%202026-12-18%20170102.png]

### Inputs & KPI Metrics
[screenshots/Screenshot%202026-12-18%20170000.png]

### Matplotlib Analytics Dashboard
[screenshots/Screenshot%202026-12-18%20170041.png]

### Gantt Chart
[screenshots/Screenshot%202026-12-18%20170052.png]
- Python
- Tkinter
- Tkinter ttk
- Visual Studio Code

## Project Structure

```text
CPU-Scheduling-Simulator/
│
├── main.py
├── gui.py
├── input_handler.py
├── fcfs.py
├── results.py
├── gantt_chart.py
├── README.md
├── .gitignore
└── FCFS_CPU_Scheduling_Simulator_Project_Report.docx
```

## How to Run

1. Install Python.
2. Clone this repository:

```bash
git clone https://github.com/AbdelrahmanAdelAbdelhamid/fcfs-cpu-scheduling-simulator
```

3. Open the project directory:

```bash
cd CPU-Scheduling-Simulator
```

4. Run the application:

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
