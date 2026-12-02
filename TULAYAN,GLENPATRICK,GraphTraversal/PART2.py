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

    def display(self):
        print("Adjacency List:")
        for vertex in range(self.__V):
            print(f"{vertex}: {self.__adj[vertex]}")


def main():
    graph = Graph(5)

    graph.addEdge(0, 1)
    graph.addEdge(0, 2)
    graph.addEdge(1, 3)
    graph.addEdge(2, 3)
    graph.addEdge(3, 4)

    graph.display()


if __name__ == "__main__":
    main()
