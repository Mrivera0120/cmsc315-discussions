# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and contrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.

# Unit 7 Discussion: Sorting Algorithms

# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares two fundamental sorting algorithms implemented in Python: Bubble Sort and Merge Sort.

The program demonstrates how sorting algorithms can be applied to a mechanical keyboard retail environment by organizing product prices and keyboard key counts in ascending order. It also evaluates how both algorithms handle different datasets and real-world edge cases.

## Learning Objectives

- Implement Bubble Sort.
- Implement Merge Sort.
- Understand divide-and-conquer.
- Compare algorithm efficiency.
- Understand how sorting algorithms handle edge cases.
- Apply sorting algorithms to real-world situations.

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add the reflection to the initial discussion post in LEO.

The reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and contrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to use each.

## Algorithm Implementation

### Bubble Sort

Bubble Sort is an iterative, comparison-based sorting algorithm that compares adjacent elements and swaps them when they are out of order.

The implementation:

- Creates a copy of the original list.
- Uses nested loops to compare adjacent elements.
- Swaps elements when necessary.
- Returns the sorted list without modifying the original dataset.

### Merge Sort

Merge Sort is a recursive sorting algorithm that uses a divide-and-conquer approach.

The implementation:

- Establishes a base case for lists containing zero or one element.
- Divides the original list into smaller halves.
- Recursively sorts each half.
- Uses a helper function to merge the sorted halves.
- Returns a new sorted list.

### Merge Helper Function

The merge function combines two sorted lists by comparing their elements and appending the smaller value to a new result list.

Once one list has been exhausted, any remaining elements from the other list are appended to the result.

## Dataset Testing

### Dataset #1: Mechanical Keyboard Prices

This dataset represents the retail prices of seven mechanical keyboards.

Original dataset:

    [89, 45, 129, 69, 159, 99, 55]

Bubble Sort result:

    [45, 55, 69, 89, 99, 129, 159]

Merge Sort result:

    [45, 55, 69, 89, 99, 129, 159]

Results match: True

Both algorithms successfully arranged the keyboard prices from lowest to highest.

### Dataset #2: Mechanical Keyboard Key Counts

This dataset represents the number of keys on eight mechanical keyboards with different layouts.

Original dataset:

    [108, 61, 87, 104, 68, 98, 75, 84]

Bubble Sort result:

    [61, 68, 75, 84, 87, 98, 104, 108]

Merge Sort result:

    [61, 68, 75, 84, 87, 98, 104, 108]

Results match: True

Both algorithms successfully arranged the keyboard key counts in ascending order.

## Edge Case Testing

### Edge Case #1: No Available Inventory

This scenario represents a customer searching for mechanical keyboards in a product category with no available inventory.

- Original list: []
- Bubble Sort result: []
- Merge Sort result: []

Both algorithms successfully handle an empty list without producing errors.

Bubble Sort skips its comparison loops, while Merge Sort immediately satisfies its base case.

### Edge Case #2: Identical Product Prices

This scenario represents different mechanical keyboards being sold at identical retail prices.

- Original list: [89, 45, 89, 129, 45, 69, 129]
- Bubble Sort result: [45, 45, 69, 89, 89, 129, 129]
- Merge Sort result: [45, 45, 69, 89, 89, 129, 129]

Both algorithms preserve duplicate values while arranging prices in ascending order.

This ensures that products are not excluded simply because they share the same retail price.

### Edge Case #3: Changing Sort Preference

This scenario represents a customer changing their sorting preference from highest-to-lowest price to lowest-to-highest price.

- Original list: [159, 129, 99, 89, 69, 55, 45]
- Bubble Sort result: [45, 55, 69, 89, 99, 129, 159]
- Merge Sort result: [45, 55, 69, 89, 99, 129, 159]

Both algorithms successfully rearrange the reverse-sorted dataset into ascending order.

This scenario represents the worst-case input for Bubble Sort in terms of the number of swaps required.

## Performance Analysis

| Characteristic | Bubble Sort | Merge Sort |
|---|---|---|
| Approach | Iterative | Recursive |
| Strategy | Adjacent comparisons | Divide-and-conquer |
| Best-case time complexity | O(n²) | O(n log n) |
| Average-case time complexity | O(n²) | O(n log n) |
| Worst-case time complexity | O(n²) | O(n log n) |
| Auxiliary space complexity | O(n) | O(n) |
| Stable sorting algorithm | Yes | Yes |
| Modifies original dataset | No | No |

### Bubble Sort Efficiency

Bubble Sort is relatively simple to implement and understand. However, its nested loops make it inefficient when processing larger datasets.

The implementation used in this assignment has a time complexity of O(n²) in all cases because it does not include an early termination mechanism.

Although traditional in-place Bubble Sort requires O(1) auxiliary space, this implementation requires O(n) auxiliary space because it creates a copy of the original list.

### Merge Sort Efficiency

Merge Sort has a time complexity of O(n log n), making it more scalable when processing larger datasets.

However, it requires additional memory to store divided and merged lists. It also uses recursion, making its implementation more complex than Bubble Sort.

### Performance Tradeoffs

Bubble Sort may be suitable for small datasets where simplicity is more important than scalability.

Merge Sort is generally more appropriate for larger datasets, such as an extensive mechanical keyboard product catalog.

This comparison is based on theoretical algorithm complexity rather than measured execution times.

## Real-World Application

Sorting algorithms can be applied to e-commerce platforms that sell mechanical keyboards and other computer peripherals.

Potential applications include:

- Sorting products by retail price.
- Organizing keyboards by the number of keys.
- Handling empty product categories.
- Preserving products with identical prices.
- Rearranging products based on customer sorting preferences.

Efficient sorting algorithms can improve the scalability and responsiveness of online product catalogs.

The datasets used in this assignment are simulated examples rather than actual retailer inventory records.

## Testing Summary

| Test Scenario | Bubble Sort | Merge Sort |
|---|---|---|
| Dataset #1: Keyboard Prices | Passed | Passed |
| Dataset #2: Keyboard Key Counts | Passed | Passed |
| Empty Inventory | Passed | Passed |
| Identical Product Prices | Passed | Passed |
| Changing Sort Preference | Passed | Passed |

All five test scenarios produced the expected results.

## Conclusion
## Conclusion

Throughout this assignment, I developed a better understanding of sorting algorithms, recursion, and the divide-and-conquer approach. Implementing Bubble Sort and Merge Sort allowed me to understand how two algorithms can produce identical results while utilizing different approaches.

One of the more challenging aspects of this assignment was understanding how Merge Sort recursively divides a dataset and uses a separate helper function to combine the sorted portions. Breaking the implementation into smaller steps and visualizing how elements were compared helped me understand this process.

Bubble Sort was easier to implement because it relies on nested loops and adjacent comparisons. However, its O(n²) time complexity makes it less efficient for larger datasets. Merge Sort offers better scalability with a time complexity of O(n log n), although its recursive structure and additional memory requirements make it more complex. Bubble Sort may be suitable for smaller datasets, while Merge Sort is generally preferable for larger datasets.

Connecting this assignment to my interest in mechanical keyboards helped me understand how sorting algorithms can be applied to e-commerce platforms, particularly when organizing product prices, keyboard layouts, and customer sorting preferences.
