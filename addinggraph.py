# graph representation
nodes = []
graph = []
node_count = 0

# Function to add a node (similar structure to yours)
def add_node(v):
    global node_count
    if v in nodes:
        print("Already there")
    else:
        node_count += 1
        nodes.append(v)

        # Add zero to each existing row
        for n in graph:
            n.append(0)

        # Create a new row with zeros
        temp = []
        for i in range(node_count):
            temp.append(0)
        graph.append(temp)
def add_edge(v1, v2):
    if v1 not in graph:
        graph[v1] = []
    if v2 not in graph:
        graph[v2] = []

    if v2 not in graph[v1]:
        graph[v1].append(v2)
    if v1 not in graph[v2]:
        graph[v2].append(v1)

def DFS(node,visited,graph):
    if node not in graph:
        print("Node not present")
        return
    if node not in visited:
        print(node)
        visited.add(node)
        for i in graph[node]:
            DFS(i,visited,graph)

# Function to print the graph
def print_graph():
    for i in range(node_count):
        for j in range(node_count):
            print(graph[i][j], end=" ")
        print()
    print("Nodes:", nodes)
# def delete_node(v):
#     global node_count

#     if v not in nodes:
#         print("Not present")
#     else:
#         index1 = nodes.index(v)

#         # Update node count
#         node_count -= 1

#         # Remove node from node list
#         nodes.remove(v)

#         # Remove corresponding row from graph
#         graph.pop(index1)

#         # Remove corresponding column from each remaining row
#         for i in graph:
#             i.pop(index1)
# def delete_edge(v1, v2):
#     if v1 not in nodes:
#         print(v1, 'not present')
#     elif v2 not in nodes:
#         print(v2, 'not present')
#     else:
#         index1 = nodes.index(v1)
#         index2 = nodes.index(v2)

#         # Remove the edge from both directions in the adjacency matrix
#         graph[index1][index2] = 0
#         graph[index2][index1] = 0
# def delete_node(v):
#     if v not in graph:
#         print("Not present")
#     else:
#         # Remove the node from the graph
#         graph.pop(v)

#         # Remove references to the node in other adjacency lists
#         for node in graph:
#             if v in graph[node]:
#                 graph[node].remove(v)

# def delete_edge(v1, v2):
#     if v1 not in graph:
#         print(f"{v1} not present")
#     elif v2 not in graph:
#         print(f"{v2} not present")
#     else:
#         # Remove v2 from v1's adjacency list if it's there
#         if v2 in graph[v1]:
#             graph[v1].remove(v2)

#         # Remove v1 from v2's adjacency list if it's there
#         if v1 in graph[v2]:
#             graph[v2].remove(v1)
# def delete_node(v):
#     if v not in graph:
#         print(f"{v} is not present in the graph")
#     else:
#         # Remove the node itself
#         graph.pop(v)

#         # Remove all edges pointing to the node 'v'
#         for key in graph:
#             adj_list = graph[key]
#             for item in adj_list:
#                 if item[0] == v:
#                     adj_list.remove(item)
#                     break  # Exit loop once the matching edge is removed

# Testing it with a few nodes
add_node("A")
add_node("B")
add_node("C")
add_node("D")
add_node("E")
print_graph()
add_edge("A","B")
add_edge("B","E")
add_edge("A","C")
add_edge("A","D")
add_edge("C","D")
add_edge("B","D")
add_edge("E","D")
DFS("A",visited,graph)

# delete_node("A")
# Print results
# print_graph()
# delete_edge("A","B")
# print_graph()
