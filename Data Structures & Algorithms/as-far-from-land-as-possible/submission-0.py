from collections import deque
class Solution:
    def maxDistance(self, grid: List[List[int]]) -> int:
        n = len(grid)
        d = deque()
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    d.append((i,j,0))
        if len(d) == 0: return -1
        res = 0
        dxy = [[1,0], [0,1], [0, -1], [-1, 0]]
        while len(d)>0:
            x,y,l = d.popleft()
            res = max(res, l)
            for dx,dy in dxy:
                nx = x + dx
                ny = y+dy
                if nx<0 or ny<0 or nx>=n or ny>=n or grid[nx][ny] == 1:
                    continue
                grid[nx][ny] = 1
                d.append((nx,ny,l+1))
        return -1 if res==0 else res

