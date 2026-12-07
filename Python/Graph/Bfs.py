from collections import deque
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

    def bfs(self,srt):
        visited = {srt}
        queue = deque([srt])

        while queue:

            curr = queue.popleft()
            print(curr, end=" ")

            for child in self.graph[curr]:
                if child not in visited:
                    visited.add(child)
                    queue.append(child)



graph1 = Graph()
graph1.addEdge('A','B')
graph1.addEdge('B','C')
graph1.addEdge('B','D')
graph1.addEdge('C','D')

graph1.bfs('A')