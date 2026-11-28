from collections import deque

class Solution:

    def __init__(self):
        self.visited = set()

    def bfs(self, grid, src) -> int:

        queue = deque()
        queue.append(src)
        self.visited.add(src)
        cnt = 0
        valid = True

        while(queue):

            x, y = queue.popleft()
            cnt += 1

            if(x == 0 or x == len(grid) - 1 or y == 0 or y == len(grid[0]) - 1):
                valid = False

            for dx, dy in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
                _x = x + dx
                _y = y + dy

                if(_x >= 0 and _x < len(grid) and _y >= 0 and _y < len(grid[0]) and grid[_x][_y] == 1 and (_x, _y) not in self.visited):
                    queue.append((_x, _y))
                    self.visited.add((_x, _y))

        if(valid):
            return cnt
        else:
            return 0
        
    
    def numEnclaves(self, grid: list[list[int]]) -> int:

        ans = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if(grid[i][j] == 1 and (i, j) not in self.visited):
                    ans += self.bfs(grid, (i, j))

        return ans


grid = [[0,0,0,1,1,1,0,1,0,0],[1,1,0,0,0,1,0,1,1,1],[0,0,0,1,1,1,0,1,0,0],[0,1,1,0,0,0,1,0,1,0],[0,1,1,1,1,1,0,0,1,0],[0,0,1,0,1,1,1,1,0,1],[0,1,1,0,0,0,1,1,1,1],[0,0,1,0,0,1,0,1,0,1],[1,0,1,0,1,1,0,0,0,0],[0,0,0,0,1,1,0,0,0,1]]
obj = Solution()
res = obj.numEnclaves(grid)
print(res)