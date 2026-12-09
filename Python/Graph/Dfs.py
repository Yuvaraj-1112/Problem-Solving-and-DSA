class Graph:
    def __init__(self):
        self.graph = {}

    def addVertex(self, vertex):
        if vertex not in self.graph:
            self.graph[vertex] = []

    def addEdge(self, vertex1, vertex2, directed = False):
        self.addVertex(vertex1)
        self.addVertex(vertex2)
        self.graph[vertex1].append(vertex2)

        if not directed:
            self.graph[vertex2].append(vertex1)

    def dfs(self, srt):
        visited = {srt}
        stack = [srt]

        while stack:
            node = stack.pop()
            print(node, end=" ")
                

            for neighbor in reversed(self.graph[node]):
                if neighbor not in visited:
                    visited.add(neighbor)
                    stack.append(neighbor)



graph1 = Graph()
graph1.addEdge('A','B')
graph1.addEdge('B','C')
graph1.addEdge('B','D')
graph1.addEdge('C','D')

graph1.dfs('A')