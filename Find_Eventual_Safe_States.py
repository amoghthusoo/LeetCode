class Solution:
    def __init__(self):
        self.adj_list = None
        self.visited = set()
        self.path_visited = set()
        self.is_safe = set()

    def dfs(self, src):

        self.visited.add(src)
        self.path_visited.add(src)

        for adj_node in self.adj_list[src]:
            if(adj_node not in self.visited):
                res = self.dfs(adj_node)
                if(res == False):
                    return False
            elif(adj_node in self.path_visited):
                return False

        self.is_safe.add(src)
        self.path_visited.remove(src)
        return True

    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:
        self.adj_list = graph

        for i in range(len(graph)):
            if(i not in self.visited):
                self.dfs(i)

        res = list(self.is_safe)
        res.sort()
        return res