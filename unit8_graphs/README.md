# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

# Unit 8 Discussion: Breadth-First Search (BFS)

## Project Overview

This project demonstrates the implementation of Breadth-First Search (BFS) using Python. The program simulates a mechanical keyboard product recommendation network, where individual keyboards are represented as nodes and recommendation relationships are represented as edges.

The purpose of this project is to demonstrate how BFS traverses a graph level by level, how modifications to a graph affect traversal order, and how the algorithm handles different edge cases.

## Real-World Application

Mechanical keyboard retailers can use graph-based recommendation systems to help customers discover related products based on characteristics such as brand, layout, and design.

Breadth-First Search allows the system to explore directly connected product recommendations before discovering products with more distant relationships.

## Concepts Demonstrated

- Graph representation using an adjacency list.
- Breadth-First Search (BFS).
- First-In, First-Out (FIFO) queue operations.
- Tracking visited nodes using a set.
- Level-by-level graph traversal.
- Adding nodes and edges to an existing graph.
- Handling disconnected graphs and missing starting nodes.
- Defensive programming and edge case testing.

## Graph Structure

The original graph contains six nodes and six undirected edges.

| Node | Adjacent Nodes |
|---|---|
| Epomaker TH108 Pro | Epomaker TH108, Aula F106 Pro |
| Epomaker TH108 | Epomaker TH108 Pro, Yunzii B98 Pro |
| Aula F106 Pro | Epomaker TH108 Pro, Yunzii B98 Pro |
| Yunzii B98 Pro | Epomaker TH108, Aula F106 Pro, KiiBOOM Phantom98 Lite |
| KiiBOOM Phantom98 Lite | Yunzii B98 Pro, TickType DP104 |
| TickType DP104 | KiiBOOM Phantom98 Lite |

The graph is undirected because recommendation relationships are represented in both directions.

## Breadth-First Search Implementation

The BFS function uses Python's `deque` to implement a queue that processes nodes in FIFO order. A set tracks visited nodes to prevent duplicate visits and repeated traversal through cycles.

The algorithm performs the following operations:

1. Verify that the starting node exists.
2. Initialize the queue and visited set.
3. Remove the first node from the queue.
4. Record the node in the traversal order.
5. Add unvisited neighboring nodes to the queue.
6. Repeat until the queue is empty.
7. Return the completed traversal order.

Unlike Depth-First Search (DFS), which explores individual branches before backtracking, BFS explores nodes level by level.

## Original BFS Traversal

**Starting Node:** Epomaker TH108 Pro

**Traversal Order:**

Epomaker TH108 Pro → Epomaker TH108 → Aula F106 Pro → Yunzii B98 Pro → KiiBOOM Phantom98 Lite → TickType DP104

All six nodes are successfully visited without duplication.

## Updated Graph and Traversal

An additional node, the Epomaker TH108 V2 Pro, is introduced and connected directly to the Epomaker TH108 Pro.

The updated graph contains seven nodes and seven undirected edges.

**Updated Traversal Order:**

Epomaker TH108 Pro → Epomaker TH108 → Aula F106 Pro → Epomaker TH108 V2 Pro → Yunzii B98 Pro → KiiBOOM Phantom98 Lite → TickType DP104

Although the new keyboard was added last, BFS visits it before more distant nodes because it is directly connected to the starting node.

## Edge Case Testing

### Edge Case #1: Different Starting Node

The TickType DP104 is selected as an alternative starting node.

**Result:** All seven nodes are visited in a different order based on their distance from the new starting node.

### Edge Case #2: Disconnected Graph

The Varmilo Minilo65 is added without any connecting edges.

**Result:** BFS visits the seven reachable nodes but excludes the disconnected keyboard because no path exists between it and the starting node.

### Edge Case #3: Missing Starting Node

The GravaStar Mercury K1 is selected as a starting node that does not exist in the graph.

**Result:** The BFS function returns an empty list without throwing an exception.

## Algorithm Efficiency

When implemented using an adjacency list, Breadth-First Search has the following complexities:

- **Time Complexity: O(V + E)** — Each reachable vertex is processed once, and its adjacent edges are examined.
- **Auxiliary Space Complexity: O(V)** — Additional memory is required for the queue, visited set, and traversal order.

V represents the number of vertices, while E represents the number of edges.

## Conclusion

This project demonstrates how Breadth-First Search can be used to explore relationships within a graph efficiently. Implementing a mechanical keyboard recommendation network provided a practical example of how graphs can represent connections between products.

The original traversal, updated traversal, and three edge cases produced the expected results, demonstrating the functionality of the BFS implementation and the importance of defensive programming.

## Reflection
Through completing this assignment, I gained a better understanding of graph representation using adjacency lists and how Breadth-First Search (BFS) utilizes a First-In, First-Out (FIFO) queue to traverse nodes level by level. I also learned how tracking visited nodes prevents duplicate visits and how adding nodes or edges can influence the traversal order.

One challenge during implementation was understanding how to prevent the algorithm from repeatedly visiting connected nodes within an undirected graph. I addressed this by using a set to track visited nodes before adding them to the queue. Additionally, testing different starting nodes, disconnected graphs, and missing starting nodes helped reinforce the importance of defensive programming.

Unlike BFS, which explores neighboring nodes before progressing to deeper levels, Depth-First Search (DFS) explores individual branches before backtracking. BFS is particularly useful for finding shortest paths in unweighted graphs, social networking, and product recommendation systems, while DFS is useful for maze exploration and cycle detection. As someone who collects and showcases mechanical keyboards, I found that creating a product recommendation network helped me better understand how graph traversal can assist customers in discovering related products.