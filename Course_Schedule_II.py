from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: list[list[int]]) -> list[int]:

        adj_list = [[] for _ in range(numCourses)]
        indegrees = [0 for _ in range(numCourses)]

        for u, v in prerequisites:
            adj_list[v].append(u)
            indegrees[u] += 1

        queue = deque()
        for node, deg in enumerate(indegrees):
            if(deg == 0):
                queue.append(node)

        res = []
        while(queue):

            popped = queue.popleft()
            res.append(popped)

            for adj_node in adj_list[popped]:
                indegrees[adj_node] -= 1
                if(indegrees[adj_node] == 0):
                    queue.append(adj_node)

        if(len(res) == numCourses):
            return res
        else:
            return []