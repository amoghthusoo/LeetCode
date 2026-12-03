class Solution:

    def __init__(self):
        self.visited = None
        self.adj_list = None

    def dfs(self, src, color) -> bool:

        self.visited[src] = color

        for adj_node in self.adj_list[src]:

            if(self.visited[adj_node] == -1):
                res = self.dfs(adj_node, (color + 1) % 2)
                if(res == False):
                    return False
            
            elif(self.visited[adj_node] == self.visited[src]):
                 return False

        return True



    def isBipartite(self, graph: list[list[int]]) -> bool:

        self.visited = [-1 for _ in range(len(graph))]
        self.adj_list = graph

        for i in range(len(graph)):
            if(self.visited[i] == -1):
                res = self.dfs(i, 0)

                if(res == False):
                    return False

        return True
    
graph = [[1, 3], [0, 2], [1, 3], [0, 2]]
obj = Solution()
result = obj.isBipartite(graph)
print(result)
