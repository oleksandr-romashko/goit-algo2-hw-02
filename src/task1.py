"""Find elements in an array using divide and conquer."""

def find_min_max(arr: list[float]) -> tuple[float, float]:
    """
    Find the minimum and maximum elements using divide and conquer.
    Returns tuple of min and max values.
    Raises ValueError if the array is empty.
    """
    if not arr:
        raise ValueError("Array must not be empty")

    if len(arr) == 1:
        return (arr[0], arr[0])
    if len(arr) == 2:
        a, b = arr
        return (min(a, b), max(a, b))

    mid = len(arr) // 2
    left = arr[:mid]
    right = arr[mid:]

    left_min, left_max = find_min_max(left)
    right_min, right_max = find_min_max(right)

    return (min(left_min, right_min), max(left_max, right_max))


if __name__ == "__main__":
    print("Starting tests for find_min_max function...")

    # Test cases
    assert find_min_max([3, 1, 4, 1, 5, 9, 2, 6, 5, 3]) == (1, 9)
    assert find_min_max([42]) == (42, 42)
    assert find_min_max([-5, -1, -3]) == (-5, -1)
    assert find_min_max([-5, 1, -3]) == (-5, 1)
    assert find_min_max([1, 2]) == (1, 2)
    assert find_min_max([2, 1]) == (1, 2)
    assert find_min_max([100, 0, 50, 25, 75]) == (0, 100)

    # Edge case - raise error when array is empty
    try:
        find_min_max([])
        assert False, "Expected ValueError"
    except ValueError:
        pass

    print("All tests passed.")
