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

    def dfsFrom(self, start):
        visited = [False] * self.__V
        print("Recursive DFS:")
        self.__dfs_visit(start, visited)
        print()

    def __dfs_visit(self, vertex, visited):
        visited[vertex] = True
        print(vertex, end=" ")

        for next_vertex in self.neighbors(vertex):
            if not visited[next_vertex]:
                self.__dfs_visit(next_vertex, visited)


def main():
    graph = Graph(5)

    graph.addEdge(0, 1)
    graph.addEdge(0, 2)
    graph.addEdge(1, 3)
    graph.addEdge(2, 3)
    graph.addEdge(3, 4)

    graph.dfsFrom(0)


if __name__ == "__main__":
    main()
