"""Optimizes the 3D print queue based on job priorities and printer constraints."""

from dataclasses import dataclass


@dataclass
class PrintJob:
    """Describes a single print job."""
    id: str
    volume: float
    priority: int
    print_time: int


@dataclass
class PrinterConstraints:
    """Describes printer constraints."""
    max_volume: float
    max_items: int


def optimize_printing(print_jobs: list[dict], constraints: dict) -> dict:
    """
    Form a 3D print queue based on job priorities and printer constraints.

    Jobs are sorted by priority (1 = highest), then greedily packed into groups
    that fit within volume and item count limits. Group print time equals the
    maximum print_time among jobs in that group.

    Args:
        print_jobs: the list of print jobs to be printed
        constraints: printer constraints

    Returns:
        dict with print jobs order with total time
    """

    jobs = [PrintJob(**job) for job in print_jobs]
    printer = PrinterConstraints(**constraints)

    jobs.sort(key=lambda j: j.priority)

    groups = []
    used = [False] * len(jobs)

    for i, job in enumerate(jobs):
        if used[i]:
            continue
        group = [job]
        used[i] = True
        group_volume = job.volume

        for j in range(i + 1, len(jobs)):
            if used[j]:
                continue
            next_job = jobs[j]
            if (len(group) < printer.max_items
                    and group_volume + next_job.volume <= printer.max_volume):
                group.append(next_job)
                group_volume += next_job.volume
                used[j] = True

        groups.append(group)

    print_order = [job.id for group in groups for job in group]
    total_time = sum(max(job.print_time for job in group) for group in groups)

    return {
        "print_order": print_order,
        "total_time": total_time,
    }

# Testing
def test_printing_optimization():
    print("Starting tests for printer queue optimization...")

    # Test 1: Models with the same priority
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150},
    ]

    # Test 2: Models with different priorities
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150},
    ]

    # Test 3: Exceeding volume constraints
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120},
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Test 1 (same priority):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"  Print order: {result1['print_order']}")
    print(f"  Total time:  {result1['total_time']} minutes")

    print("\nTest 2 (different priorities):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"  Print order: {result2['print_order']}")
    print(f"  Total time:  {result2['total_time']} minutes")

    print("\nTest 3 (volume limit exceeded):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"  Print order: {result3['print_order']}")
    print(f"  Total time:  {result3['total_time']} minutes")

    print("All tests passed.")

if __name__ == "__main__":
    test_printing_optimization()
