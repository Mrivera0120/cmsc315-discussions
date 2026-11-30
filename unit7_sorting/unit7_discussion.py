"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    # Create a copy to preserve the original list
    arr = lst.copy()
    # Determine the number of elements in the list
    n = len(arr)
    # Iterate through the list using an outer loop
    for i in range(n - 1):
        # Compare adjacent elements, excluding sorted elements
        for j in range(n - i - 1):
            # Swap adjacent elements if they are out of order
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    # Return the sorted list
    return arr

def merge_sort(lst):
    # Base Case: A list with zero or one element is already sorted
    if len(lst) <= 1:
        return lst.copy()
    # Determine the midpoint of the list
    mid = len(lst) // 2
    # Divide the list into two halves and recursively sort each half
    left = merge_sort(lst[:mid])
    right = merge_sort(lst[mid:])
    # Merge the two sorted halves and return the sorted list
    return merge(left, right)

def merge(left, right):
    # Create an empty list to store the merged elements
    result = []
    # Intialize indices for the left and right lists
    i = 0
    j = 0
    # Compare elements while both lists have remaining values
    while i < len(left) and j < len(right):
        # Add the smaller elemnt to the result list
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    # Append any remaining elements from the left list
    result.extend(left[i:])
    # Append any remaining elements from the right list
    result.extend(right[j:])
    # Return the merged sorted list
    return result


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")
    # Create an unsorted list representing keyboard prices.
    dataset1 = [89, 45, 129, 69, 159, 99, 55]
    # Display the original unsorted list
    print("Original keyboard prices:", dataset1)
    # Sort the dataset using Bubble Sort
    bubble_result1 = bubble_sort(dataset1)
    print("Bubble Sort Result:", bubble_result1)
    # Sort the same dataset using Merge Sort
    merge_result1 = merge_sort(dataset1)
    print("Merge Sort Result:", merge_result1)
    # Verify that both algorithm produce the same result
    print("Results match:", bubble_result1 == merge_result1)

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")
    # Create an unsorted list representing keyboard key counts
    dataset2 = [108, 61, 87, 104, 68, 98, 75, 84]
    # Display the original unsorted list
    print("Original Keyboard Key Counts:", dataset2)
    # Sort the dataset using Bubble Sort
    bubble_result2 = bubble_sort(dataset2)
    print("Bubble Sort Result:", bubble_result2)
    # Sort the same dataset using Merge Sort
    merge_result2 = merge_sort(dataset2)
    print("Merge Sort Result:", merge_result2)
    # Compare the results of both sorting algorithms
    print("Results match:", bubble_result2 == merge_result2)
    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")
    print("\n=== EDGE CASE #1: NO AVAILABLE INVENTORY ===")
    # Simulate a product category with no available keyboards
    empty_inventory = []
    print("Original Inventory:", empty_inventory)
    print("Bubble Sort result:", bubble_sort(empty_inventory))
    print("Merge Sort result:", merge_sort(empty_inventory))

    print("Explanation: both algorithms handle an empty inventory without errors.")

    print("\n=== EDGE CASE #2: IDENTICAL PRODUCT PRICES ===")
    # Simulate different keyboard models with identical prices
    duplicate_prices = [89, 45, 89, 129, 45, 69, 129]
    print("Original Prices:", duplicate_prices)
    print("Bubble Sort result:", bubble_sort(duplicate_prices))
    print("Merge Sort result:", merge_sort(duplicate_prices))

    print("Explanation: Both algorithms preserve duplicate prices while sorting.")

    print("\n=== EDGE CASE #3: CHANGING SORT PREFERENCE ===")
    # Simulate keyboard prices previously sorted in descending order
    descending_prices = [159, 129, 99, 89, 69, 55, 45]
    print("Original Prices:", descending_prices)
    print("Bubble Sort result:", bubble_sort(descending_prices))
    print("Merge Sort result:", merge_sort(descending_prices))

    print("Explanation: Both algorithms rearrange prices into ascending order.")






if __name__ == "__main__":
    main()