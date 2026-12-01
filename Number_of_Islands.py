from collections import deque

class Solution:
    def __init__(self):
        self.visited = set()

    def bfs(self, grid, src):

        queue = deque()
        queue.append(src)
        self.visited.add(src)

        while(queue):

            i, j = queue.popleft()

            for di, dj in [(0, -1), (-1, 0), (0, 1), (1, 0)]:
                _i = i + di
                _j = j + dj

                if(_i >= 0 and _i < len(grid) and _j >= 0 and _j < len(grid[0]) and grid[_i][_j] == "1" and (_i, _j) not in self.visited):
                    self.visited.add((_i, _j))
                    queue.append((_i, _j))


    def numIslands(self, grid: list[list[str]]) -> int:

        components = 0

        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if(grid[i][j] == "1" and (i, j) not in self.visited):
                    self.bfs(grid, (i, j))
                    components += 1

        return components

grid = [["1", "1", "0", "0", "0"], ["1", "1", "0", "0", "0"], ["0", "0", "1", "0", "0"], ["0", "0", "0", "1", "1"]]
obj = Solution()
result = obj.numIslands(grid)
print(result)