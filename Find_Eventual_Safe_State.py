from collections import deque

class Solution:
    def eventualSafeNodes(self, graph: list[list[int]]) -> list[int]:

        adj_list = [[] for _ in range(len(graph))]
        indegress = [0 for _ in range(len(graph))]

        for node, adj_nodes in enumerate(graph):
            for adj_node in adj_nodes:
                adj_list[adj_node].append(node)
                indegress[node] += 1

        queue = deque()
        for node, indeg in enumerate(indegress):
            if(indeg == 0):
                queue.append(node)

        res = []
        while(queue):

            popped = queue.popleft()
            res.append(popped)

            for adj_node in adj_list[popped]:
                indegress[adj_node] -= 1
                if(indegress[adj_node] == 0):
                    queue.append(adj_node)

        res.sort()
        return res
