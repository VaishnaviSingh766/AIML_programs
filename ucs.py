
import heapq

def UCS(graph, start, goal):
    pq = [(0, start, [start])]
    visited = set()

    while pq:
        cost, node, path = heapq.heappop(pq)

        if node == goal:
            print("Path:", path)
            print("Total cost:", cost)
            return

        if node not in visited:
            visited.add(node)

            for neighbour, weight in graph[node]:
                if neighbour not in visited:
                    heapq.heappush(
                        pq, (cost + weight, neighbour,
                             path + [neighbour])
                    )

    print("Path not found")


graph = {}
n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    graph[node] = []

e = int(input("Enter number of edges: "))

for i in range(e):
    u, v, w = input("Enter edge and cost (u v cost): ").split()
    graph[u].append((v, int(w)))

start = input("Enter start node: ")
goal = input("Enter goal node: ")

UCS(graph, start, goal)
