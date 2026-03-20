"""
Main entry point to showcase functionalities of the implemented algorithms.
"""

from algorithms import binary_search, bubble_sort

def example_binary_search():
    """
    Example function to showcase binary search.
    """
    print("--- Binary Search Example ---")
    
    # We must provide a sorted array for binary search
    arr = [2, 3, 4, 10, 40]
    target = 10
    
    print(f"Array: {arr}")
    print(f"Target: {target}")
    
    result = binary_search(arr, target)
    
    if result != -1:
        print(f"Element is present at index {result}")
    else:
        print("Element is not present in array")
    print()


def example_bubble_sort():
    """
    Example function to showcase bubble sort.
    """
    print("--- Bubble Sort Example ---")
    
    arr = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original Array: {arr}")
    
    sorted_arr = bubble_sort(arr)
    
    print(f"Sorted Array: {sorted_arr}")
    print()


def main():
    """
    Main method that serves as the entry point to showcase functionality.
    """
    print("Showcasing Algorithms...")
    print()
    
    example_binary_search()
    example_bubble_sort()


if __name__ == "__main__":
    main()
