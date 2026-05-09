from collections import deque

class Graph:
    def __init__(self):
        self._adj = {}

    def add_edge(self, u, v, directed=False):
        self._adj.setdefault(u, []).append(v)
        self._adj.setdefault(v, [])
        if not directed:
            self._adj[v].append(u)

    def bfs(self, start):
        visited, queue, result = {start}, deque([start]), []
        while queue:
            node = queue.popleft()
            result.append(node)
            for nb in self._adj.get(node, []):
                if nb not in visited:
                    visited.add(nb)
                    queue.append(nb)
        return result

    def dfs(self, start):
        visited, result = set(), []
        def _dfs(node):
            visited.add(node)
            result.append(node)
            for nb in self._adj.get(node, []):
                if nb not in visited:
                    _dfs(nb)
        _dfs(start)
        return result

    def has_path(self, start, end):
        return end in self.bfs(start)

if __name__ == "__main__":
    g = Graph()
    for u, v in [("A","B"),("A","C"),("B","D"),("C","D"),("D","E")]:
        g.add_edge(u, v)

    print("BFS:", g.bfs("A"))        # ['A','B','C','D','E']
    print("DFS:", g.dfs("A"))        # ['A','B','D','C','E']
    print("Yo'l A->E:", g.has_path("A","E"))  # True
