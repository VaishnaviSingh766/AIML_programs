def DFS(graph, node, visited):
    if node not in visited:
        print(node, end=" ")
        visited.append(node)

        for neighbour in graph[node]:
            DFS(graph, neighbour, visited)


# Dynamic input
graph = {}
n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    neighbour = input("Enter neighbours: ").split()
    graph[node] = neighbour

start = input("Enter starting node: ")

print("DFS Traversal:")
DFS(graph, start, [])