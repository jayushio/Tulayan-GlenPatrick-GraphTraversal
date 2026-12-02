class Graph:
    def __init__(self, vertex_count):
        self.__V = vertex_count
        self.__adj = []

        for vertex in range(vertex_count):
            self.__adj.append([])

    def addEdge(self, first, second):
        self.__adj[first].append(second)
        self.__adj[second].append(first)

    def neighbors(self, vertex):
        return self.__adj[vertex]

    def bfs(self, start):
        visited = [False] * self.__V
        distance = [-1] * self.__V
        parent = [-1] * self.__V
        queue = [start]

        visited[start] = True
        distance[start] = 0

        print("BFS:")

        while queue:
            current = queue.pop(0)
            print(current, end=" ")

            for next_vertex in self.neighbors(current):
                if not visited[next_vertex]:
                    visited[next_vertex] = True
                    distance[next_vertex] = distance[current] + 1
                    parent[next_vertex] = current
                    queue.append(next_vertex)

        print()
        print("Distance:", distance)
        print("Parent:", parent)


def main():
    graph = Graph(5)

    graph.addEdge(0, 1)
    graph.addEdge(0, 2)
    graph.addEdge(1, 3)
    graph.addEdge(2, 3)
    graph.addEdge(3, 4)

    graph.bfs(0)


if __name__ == "__main__":
    main()
