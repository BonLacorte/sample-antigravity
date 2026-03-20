"""
This module provides implementations of common algorithms.
Specifically, it includes binary search and bubble sort algorithms.
"""

def binary_search(arr, target):
    """
    Perform a binary search on a sorted list to find the index of the target.
    
    Args:
        arr (list): A sorted list of elements.
        target (any): The element to search for.
        
    Returns:
        int: The index of the target if found, otherwise -1.
    """
    left = 0
    right = len(arr) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        # Check if target is present at mid
        if arr[mid] == target:
            return mid
        # If target is greater, ignore left half
        elif arr[mid] < target:
            left = mid + 1
        # If target is smaller, ignore right half
        else:
            right = mid - 1
            
    # Target is not present in the list
    return -1


def bubble_sort(arr):
    """
    Sort a list of elements using the bubble sort algorithm in ascending order.
    
    Args:
        arr (list): The list to be sorted.
        
    Returns:
        list: The sorted list. Note that the sorting is done in-place.
    """
    n = len(arr)
    
    # Traverse through all elements in the list
    for i in range(n):
        swapped = False
        
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
                
        # If no two elements were swapped by inner loop, then break
        if not swapped:
            break
            
    return arr
