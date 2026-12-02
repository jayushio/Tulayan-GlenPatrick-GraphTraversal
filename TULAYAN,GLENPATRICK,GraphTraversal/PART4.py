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

    def iterativeDFS(self, start):
        visited = [False] * self.__V
        stack = [start]

        print("Iterative DFS:")

        while len(stack) > 0:
            current = stack.pop()

            if visited[current]:
                continue

            visited[current] = True
            print(current, end=" ")

            for next_vertex in reversed(self.neighbors(current)):
                if not visited[next_vertex]:
                    stack.append(next_vertex)

        print()


def main():
    graph = Graph(5)

    graph.addEdge(0, 1)
    graph.addEdge(0, 2)
    graph.addEdge(1, 3)
    graph.addEdge(2, 3)
    graph.addEdge(3, 4)

    graph.iterativeDFS(0)


if __name__ == "__main__":
    main()
