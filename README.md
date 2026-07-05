<p align="center">
  <img align="center" src="./assets/thumbnail.png" width="600" title="Project thumbnail" alt="project thumbnail">
</p>

#### [# goit-algo2-hw-02](https://github.com/topics/goit-algo2-hw-02) <!-- omit in toc -->

## Divide and Conquer & Greedy Algorithms implementations in Python <!-- omit in toc -->

This project covers two independent algorithmic problems solved using classic strategies:

* **[Divide and Conquer](https://en.wikipedia.org/wiki/Divide-and-conquer_algorithm)** - finding the minimum and maximum elements in an array recursively in O(n) time.
* **[Greedy Algorithm](https://en.wikipedia.org/wiki/Greedy_algorithm)** - optimizing a 3D printer job queue by grouping tasks based on priority and printer constraints.

## Table of Contents <!-- omit in toc -->
- [Requirements](#requirements)
  - [Task 1: Finding Min and Max Elements](#task-1-finding-min-and-max-elements)
    - [Description](#description)
    - [Acceptance Criteria](#acceptance-criteria)
  - [Task 2: 3D Printer Queue Optimization](#task-2-3d-printer-queue-optimization)
    - [Description](#description-1)
    - [Technical requirements](#technical-requirements)
    - [Acceptance Criteria](#acceptance-criteria-1)
- [Tasks Solution](#tasks-solution)
  - [Task 1](#task-1)
  - [Task 2](#task-2)
- [Project Setup \& Run Instructions](#project-setup--run-instructions)
  - [Prerequisites](#prerequisites)
  - [Setting Up the Development Environment](#setting-up-the-development-environment)
    - [Clone the Repository](#clone-the-repository)
  - [Run the code](#run-the-code)
    - [Run code locally](#run-code-locally)
      - [For Linux and macOS:](#for-linux-and-macos)
      - [For Windows:](#for-windows)
- [License](#license)

## Requirements

### Task 1: Finding Min and Max Elements

#### Description

Implement a function that finds the maximum and minimum elements in an array using the **divide and conquer** strategy.

#### Acceptance Criteria

1. The function accepts an array of numbers of arbitrary length.
2. A recursive approach is used.
3. Returns a tuple of values `(minimum, maximum)`.
4. Algorithm complexity is O(n).

### Task 2: 3D Printer Queue Optimization

#### Description

Develop a program to optimize a 3D printing job queue for a university lab, taking into account task priorities and printer constraints using a **greedy algorithm**.

1. Each print job contains: `id`, `model volume`, `priority`, and `print_time`.
1. Implement `optimize_printing` function, that:
   * considers task priority.
   * groups models for simultaneous printing within volume and item count limits
   * checks volume and quantity constraints
   * returns optimal print order
1. Optimal print jobs order and total time of all print jobs is printed out.

#### Technical requirements

1. Expected `optimize_printing` function output:
   ```python
    {
        "print_order": ["M1", "M2", "M3"],  # print jobs print order
        "total_time": 360  # total time in minutes
    }
    ```
2. Print jobs Input format:
   ```python
   print_jobs = [
      {
          "id": str,  # unique identifier
          "volume": float,  # volume in cm³ (> 0)
          "priority": int,  # priority (1, 2 or 3)
          "print_time": int  # print time in minutes (> 0)
      }
   ]
   ```
3. Printer constraints format:
   ```python
    printer_constraints = {
        "max_volume": float,  # maximum volume for printing
        "max_items": int  # maximum count of models
    }
   ```
4. Priority levels:
   * `1` (highest) - thesis / diploma projects
   * `2` - lab assignments
   * `3` (lowest) - personal projects

#### Acceptance Criteria

1. The program groups models for simultaneous printing without exceeding printer constraints.
2. Jobs with higher priority are processed first.
3. Group print time is calculated as the maximum time among models in the group.
4. The program handles all test scenarios:
   * same priority
   * different priorities
   * printer constraints exceeded.
5. Code uses `dataclass` for data structures.

## Tasks Solution

### Task 1

The solution to the **Task 1** is located in the [src/task1.py](src/task1.py).

The list of numbers is split in half recursively until reaching base cases (1 or 2 elements). Each call processes a sublist half the size. `min` and `max` values from each half are compared and merged upward.  This yields `O(n)` time complexity with no extra passes.

Several tests added to check correctness of the function operation.

**Comments on acceptance criteria:**

1. Arbitrary length
   Function `def find_min_max(num_list: list[float])` works for any non-empty list.
2. Recursive approach
   Inside of function `find_min_max` it calls itself (`left_min, left_max = find_min_max(num_list[:mid])`) unless one of base scenarios is not reached.
3. Returns a tuple of `min`, `max` values.
   Function `find_min_max` returns `tuple` of `min` and `max` value (`tuple[float, float]`).
4. Algorithm complexity is O(n).
   Each element is visited exactly once across all recursive calls, providing O(n) complexity.

**Additional precautions:**

- Function is handling edge case, when list is empty preventing infinite recursion. Additional test is added for such case.

### Task 2

**Task 2** - Jobs are sorted by priority (ascending). A greedy pass then builds groups: for each ungrouped job, subsequent jobs are added to the same group as long as the total volume and item count stay within printer limits. The result includes the full print order and cumulative time.

## Project Setup & Run Instructions

### Prerequisites

* Python 3.10 or later
* Git (optional, for cloning)

### Setting Up the Development Environment

#### Clone the Repository

```bash
git clone https://github.com/oleksandr-romashko/goit-algo2-hw-02.git
cd goit-algo2-hw-02
```

There are no external dependencies (standard Python library only), so no need to create and activate a virtual environment.

### Run the code

#### Run code locally

##### For Linux and macOS:

```bash
python3 src/task1.py
python3 src/task2.py
```

##### For Windows:

```bash
python src\task1.py
python src\task2.py
```

## License

This project is licensed under the [MIT License](./LICENSE).
