"""
Task 1: Finding the maximum and minimum elements using divide and conquer method.

This implementation uses a recursive approach to find min and max values
with O(n) time complexity.
"""


def find_min_max(arr: list) -> tuple:
    """
    Finds the minimum and maximum elements in an array using divide and conquer.
    
    Args:
        arr: List of numbers of arbitrary length
        
    Returns:
        Tuple of (minimum, maximum) values
        
    Time Complexity: O(n)
    Space Complexity: O(log n) due to recursion stack
    """
    if not arr:
        raise ValueError("Array cannot be empty")
    
    # Base case: single element
    if len(arr) == 1:
        return (arr[0], arr[0])
    
    # Base case: two elements
    if len(arr) == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))
    
    # Divide: split array into two halves
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])
    
    # Conquer: combine results from both halves
    overall_min = min(left_min, right_min)
    overall_max = max(left_max, right_max)
    
    return (overall_min, overall_max)


# Testing
if __name__ == "__main__":
    print("=" * 50)
    print("Task 1: Find Min and Max using Divide and Conquer")
    print("=" * 50)
    
    # Test cases
    test_cases = [
        [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5],
        [10, 20, 30, 40, 50],
        [-5, -10, -3, -8, -1],
        [42],
        [7, 3],
        [100, -50, 25, -75, 0, 15, -100, 200],
        list(range(1, 101))  # 1 to 100
    ]
    
    for i, test_arr in enumerate(test_cases, 1):
        min_val, max_val = find_min_max(test_arr)
        if len(test_arr) <= 10:
            print(f"\nTest {i}: Array = {test_arr}")
        else:
            print(f"\nTest {i}: Array with {len(test_arr)} elements")
        print(f"  Minimum: {min_val}")
        print(f"  Maximum: {max_val}")
        
        # Verify correctness
        assert min_val == min(test_arr), f"Min value mismatch in test {i}"
        assert max_val == max(test_arr), f"Max value mismatch in test {i}"
    
    print("\n" + "=" * 50)
    print("All tests passed successfully! ✓")
    print("=" * 50)
