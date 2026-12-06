"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """
    # Return an empty list if the starting node doesn't exist
    if start not in graph:
        return []
    # Track visited nodes to prevent revisiting them
    visited = set()
    # Store the order in which nodes are visited
    traversal_order = []
    # Use a queue to process nodes in FIFO order, allowing PFS to explore the graph level by level
    queue = deque([start])
    # Mark the starting node as visited
    visited.add(start)
    # Continue traversal until the queue is empty
    while queue:
        # Remove the first node from the queue
        current_node = queue.popleft()
        # Record the current node in the traversal order
        traversal_order.append(current_node)
        # Explore the current node's adjacent neighbors
        for neighbor in graph[current_node]:
            # Only process neighbors that have not been visited
            if neighbor not in visited:
                # Mark the neighbor as visited to prevent duplicates
                visited.add(neighbor)
                # Add neighbors to the queue for level-by-level traversal
                queue.append(neighbor)
    # Unlike DFS, which explores one branch deeply before backtracking, BFS explores neighboring nodes first.

    # Return the completed traversal order
    return traversal_order

def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    # Nodes represent individual mechanical keyboards.
    # Edges represent recommendation relationships between keyboards
    # based on similarities in brand, layout, or design.
    graph = {
        "Epomaker TH108 Pro": ["Epomaker TH108", "Aula F106 Pro"],
        "Epomaker TH108": ["Epomaker TH108 Pro", "Yunzii B98 Pro"],
        "Aula F106 Pro": ["Epomaker TH108 Pro", "Yunzii B98 Pro"],
        "Yunzii B98 Pro": ["Epomaker TH108", "Aula F106 Pro",
                           "KiiBOOM Phantom98 Lite"],
        "KiiBOOM Phantom98 Lite": ["Yunzii B98 Pro", "TickType DP104"],
        "TickType DP104": ["KiiBOOM Phantom98 Lite"]
    }

    # Display each keyboard and its adjacent recommendations.
    print("\n=== GRAPH STRUCTURE ===")
    for keyboard, recommendations in graph.items():
        print(f"{keyboard}: {', '.join(recommendations)}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    # Select the starting node for BFS.
    start_node = "Epomaker TH108 Pro"

    # BFS visits directly connected keyboards first before
    # exploring recommendations that are further away.
    traversal_order = bfs(graph, start_node)

    # Display the starting node and traversal order.
    print(f"Starting node: {start_node}")
    print(f"Traversal order: {' -> '.join(traversal_order)}")

    print("\n=== UPDATED GRAPH ===")

    # Add a new keyboard to the recommendation network.
    new_keyboard = "Epomaker TH108 V2 Pro"

    # Connect the new keyboard to the starting node.
    graph[new_keyboard] = [start_node]

    # Add the reverse connection to maintain an undirected graph.
    graph[start_node].append(new_keyboard)

    # Display the updated graph structure.
    for keyboard, recommendations in graph.items():
        print(f"{keyboard}: {', '.join(recommendations)}")

    # Perform BFS again to demonstrate the updated traversal.
    updated_traversal = bfs(graph, start_node)

    print("\n=== UPDATED BFS TRAVERSAL ===")
    print(f"Starting node: {start_node}")
    print(f"Traversal order: {' -> '.join(updated_traversal)}")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    print("\n--- EDGE CASE #1: DIFFERENT STARTING NODE ---")
    # Select a different starting keyboard to demonstrate
    # how the starting node affects the traversal order.
    different_start = "TickType DP104"

    different_traversal = bfs(graph, different_start)

    print(f"Starting node: {different_start}")
    print(f"Traversal order: {' -> '.join(different_traversal)}")

    print("Explanation: BFS visits nodes based on their distance "
          "from the selected starting node.")

    print("\n--- EDGE CASE #2: DISCONNECTED GRAPH ---")
    # Create a copy of the graph to preserve the original structure.
    disconnected_graph = graph.copy()

    # Add a keyboard with no recommendation connections.
    disconnected_graph["Varmilo Minilo65"] = []

    # Perform BFS from the original starting node.
    disconnected_traversal = bfs(disconnected_graph, start_node)

    print("Disconnected node: Varmilo Minilo65")
    print(f"Starting node: {start_node}")
    print(f"Traversal order: {' -> '.join(disconnected_traversal)}")

    print("Explanation: BFS only visits nodes that are reachable "
          "from the starting node. Disconnected nodes are not visited.")

    print("\n--- EDGE CASE #3: MISSING STARTING NODE ---")
    # Select a keyboard that does not exist in the graph.
    missing_start = "GravaStar Mercury K1"

    # Perform BFS using the nonexistent starting node.
    missing_traversal = bfs(graph, missing_start)

    print(f"Starting node: {missing_start}")
    print(f"Traversal order: {missing_traversal}")

    print("Explanation: BFS returns an empty list when the starting "
          "node does not exist, preventing an error.")

if __name__ == "__main__":
    main()