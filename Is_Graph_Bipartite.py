from collections import deque

class Solution:

    def __init__(self):
        self.adj_list = []
        self.visited = set()

    def bfs(self, src):

        queue = deque()
        queue.append(src)
        self.visited.add(src)
        levels = []
        while(queue):

            n = len(queue)
            level = []
            for _ in range(n):

                popped = queue.popleft()
                level.append(popped)

                for adj_node in self.adj_list[popped]:
                    if(adj_node not in self.visited):
                        self.visited.add(adj_node)
                        queue.append(adj_node)

            levels.append(level)

        return levels

    def isBipartite(self, graph: list[list[int]]) -> bool:

        for adj_nodes in graph:
            self.adj_list.append(set(adj_nodes))

        components = []
        for node in range(len(self.adj_list)):
            if(node not in self.visited):
                component = self.bfs(node)
                components.append(component)


        for component in components:
            for level in component:

                i = 0
                while(i < len(level)):
                    j = i + 1
                    while(j < len(level)):

                        if(level[j] in self.adj_list[level[i]]):
                            return False
                        
                        j += 1
                    i += 1

        return True
    
graph = [[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]
obj = Solution()
result = obj.isBipartite(graph)
print(result)

            

