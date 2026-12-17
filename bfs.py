
def BFS(graph, start):
    visited = []
    queue = [start]

    while queue:
        node = queue.pop(0)
    
        if node not in visited:
            print(node, end=" ")
            visited.append(node)

            for neighbour in graph[node]:
                if neighbour not in visited and neighbour not in queue:
                    queue.append(neighbour)


graph = {}
n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    neighbours = input("Enter neighbours separated by spaces: ").split()
    graph[node] = neighbours

start = input("Enter starting node: ")

print("BFS Traversal:")
BFS(graph, start)
