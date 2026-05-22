# PyTaskMonitor - Python Threading vs Multiprocessing Task Manager

A comprehensive educational project demonstrating the differences between **Threading** and **Multiprocessing** in Python through a practical Task Manager that monitors system resources and executes computational tasks.

---

## 📋 Table of Contents

- [About](#-about)
- [Features](#-features)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Thread vs Process](#-thread-vs-process)
- [Performance Analysis](#-performance-analysis)
- [Examples](#-examples)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 About

**PyTaskMonitor** is an educational project designed to help developers understand the fundamental differences between Threading and Multiprocessing in Python. It provides:

- **Real-time System Monitoring**: CPU and RAM usage tracking
- **Process Management**: View and manage active system processes
- **Task Execution**: Run computational tasks using both Threads and Processes
- **Performance Comparison**: Analyze execution time, CPU usage, and efficiency
- **Safe Task Control**: Graceful Thread stopping with Event flags and forced Process termination

This project is perfect for learning:
- When to use Threading vs Multiprocessing
- How Python's GIL (Global Interpreter Lock) affects performance
- Safe task management and termination strategies
- System resource monitoring with `psutil`

---

## ✨ Features

### System Monitoring
- ✅ Real-time CPU usage percentage
- ✅ Real-time RAM usage (used/total)
- ✅ List of active system processes with PID, name, and resource usage

### Task Execution
- ✅ Run computational tasks with **Threads** (I/O-bound)
- ✅ Run computational tasks with **Processes** (CPU-bound)
- ✅ Two sample tasks:
  - **Prime Number Finder**: CPU-intensive computation
  - **Heavy Computation**: Mathematical operations with large iterations

### Task Management
- ✅ Display active Threads and Processes
- ✅ Stop Threads gracefully using Event flags
- ✅ Terminate Processes forcefully using `terminate()`/`kill()`
- ✅ Select specific tasks by ID/PID for stopping
- ✅ Automatic cleanup after task completion

### Performance Analysis
- ✅ Execution time measurement
- ✅ CPU usage comparison
- ✅ Memory consumption tracking
- ✅ Detailed performance reports for Thread vs Process

---

## 🚀 Installation

### Prerequisites

- Python 3.7 or higher
- pip package manager

### Setup
```bash
# Clone the repository
git clone https://github.com/yourusername/pytaskmonitor.git
cd pytaskmonitor

# Install dependencies
pip install psutil

# Run the application
python main.py

### Dependencies

txt
psutil>=5.9.0

---

## 📖 Usage

After running `main.py`, you'll see an interactive menu:


=== PyTaskMonitor - Thread vs Process Manager ===
1. Show System Info (CPU, RAM, Processes)
2. Run task with Thread
3. Run task with Process
4. Show active tasks
5. Stop a Thread
6. Stop a Process
7. Performance Analysis
8. Exit

### Example Workflow

#### 1️⃣ View System Information


Enter choice: 1

📊 System Information:
CPU Usage: 45.2%
RAM Usage: 8.3 GB / 16.0 GB (51.9%)

Active Processes:
PID: 1234 | chrome | CPU: 12.3% | Memory: 512 MB
PID: 5678 | python | CPU: 5.1% | Memory: 128 MB
...

#### 2️⃣ Run Task with Thread


Enter choice: 2

Select task type:
1. Find Prime Numbers
2. Heavy Computation
Enter task type: 1

Enter start: 1
Enter end: 100000

🧵 Thread 1 started: Find Primes (1-100000)
🆔 Thread ID: 1
⏱️ Start time: 14:23:45

#### 3️⃣ Run Task with Process


Enter choice: 3

Select task type: 1
Enter start: 1
Enter end: 1000000

🚀 Process started: Find Primes (1-1000000)
🆔 PID: 12345
⏱️ Start time: 14:24:10

#### 4️⃣ View Active Tasks


Enter choice: 4

--- Active Tasks ---

🧵 Active Threads:
  ID: 1 | Find Primes (1-100000) | Status: Running | CPU: 25%

🚀 Active Processes:
  PID: 12345 | Find Primes (1-1000000) | Status: Running | CPU: 98%

#### 5️⃣ Stop a Thread


Enter choice: 5

🧵 Active Threads:
  ID: 1 | Find Primes (1-100000)

Enter Thread 

## 🎯 About the Project

**PyTaskMonitor** is a simple yet powerful Task Manager built in Python that demonstrates:

- System monitoring (CPU %, RAM, active processes)
- Executing the same computational task as both:
  - A **Thread**
  - A **Process**
- Gracefully stopping Threads using a **stop flag**
- Forcefully terminating Processes using **terminate()**
- Comparing performance, CPU usage, and speed between Threads and Processes

This project helps you understand:
- When to use Threads vs Processes
- How Python's **GIL** affects parallelism
- Correct ways to manage and stop long-running tasks
- How system resources behave during concurrent execution

---

## ✨ Features

### System Monitoring
- Real-time CPU usage percentage
- Real-time RAM usage
- Full list of active system processes with:
  - PID
  - Name
  - CPU%
  - Memory usage

### Task Execution (Thread & Process)
- Run **Prime Number Finder** (CPU-heavy)
- Run **Heavy Computation Loop**
- Execute the same task using either:
  - Thread
  - Process

### Task Management
- Display active Threads and Processes
- Stop a Thread gracefully using an Event flag
- Stop a Process immediately using terminate()
- Track:
  - Start time
  - Status
  - Resource usage (for Processes)
  - Task type

### Performance Analytics
- Measure:
  - Execution time
  - CPU load
  - Memory usage
- Compare Thread vs Process for identical tasks
- Generate a clear summary report

---

## 🚀 Installation

### Requirements
- Python 3.7+
- psutil

### Setup
```bash
git clone https://github.com/yourusername/pytaskmonitor.git
cd pytaskmonitor
pip install psutil
python main.py

---

## 📖 Usage

Run the application:

bash
python main.py

You will see a menu like:


=== PyTaskMonitor - Thread vs Process Manager ===
1. Show System Info
2. Run task with Thread
3. Run task with Process
4. Show active tasks
5. Stop a Thread
6. Stop a Process
7. Run Performance Analysis
8. Exit

---

## 🧪 Examples

### 1️⃣ Show System Info


Enter choice: 1

CPU Usage: 37.8%
RAM Usage: 6.4 GB / 16 GB (40%)

Active Processes:
PID: 1124 | chrome.exe | CPU: 11.2% | Memory: 420 MB
PID: 8800 | python.exe | CPU: 4.7% | Memory: 130 MB

---

### 2️⃣ Run a Task with Thread


Enter choice: 2

Select task:
1. Prime Number Finder
2. Heavy Computation
Enter: 1

Enter start: 1
Enter end: 100000

Thread 1 started: Prime Number Finder (1–100000)

---

### 3️⃣ Run a Task with Process


Enter choice: 3
Select task: 1
Start: 1
End: 200000

Process started
PID: 9321

---

### 4️⃣ Stop a Thread


Enter choice: 5
Active threads:
ID: 1 | Prime Finder | Running

Enter ID: 1
Stopping thread...
Thread stopped successfully.

---

### 5️⃣ Stop a Process


Enter choice: 6
Active processes:
PID: 9321 | Prime Finder

Enter PID: 9321
Terminating process...
Process terminated.

---

## 📁 Project Structure


pytaskmonitor/
│── main.py              # Main menu & UI
│── task_runner.py       # Thread & Process manager
│── utils.py             # CPU-heavy and helper functions
│── performance.py       # Thread vs Process benchmarking
└── README.md

---

## 🔍 Thread vs Process

| Aspect | Thread | Process |
|--------|--------|----------|
| Memory | Shared | Separate |
| CPU Usage | Limited by GIL | Can use multiple CPU cores |
| Best for | I/O-bound tasks | CPU-bound tasks |
| Start speed | Fast | Slower |
| Safety | Lower (shared state) | Higher (isolated memory) |
| Stopping | Soft (flag) | Hard (terminate) |

---

## 📊 Performance Analysis

The project includes a toolkit that measures:

- Execution time
- CPU usage
- RAM usage
- Efficiency scores
- Total cost of execution

Typical results:

- Threads are faster to start, but slower for CPU-heavy tasks (GIL limitation)
- Processes consume more memory, but run CPU-heavy tasks much faster
- Processes achieve true parallelism on multicore systems


## 🔥 Example: Stopping a Process (Hard Stop)

python
process.terminate()
process.kill()

---

## 🤝 Contributing

Pull requests and suggestions are welcome.

---

## 📄 License

MIT License


If you want, I can also generate:
- a more stylish version with badges  
- images/diagrams for Threads vs Processes  
- a separate performance-report template