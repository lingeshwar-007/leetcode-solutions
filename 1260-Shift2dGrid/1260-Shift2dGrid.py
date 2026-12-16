# Last updated: 12/16/2026, 11:36:23 AM
class Solution:
    def shiftGrid(self, grid: List[List[int]], k: int) -> List[List[int]]:
        m = len(grid)
        n = len(grid[0])
        total = m * n
        k%=total
        ans=[[0]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                oin=i*n+j
                nin=(oin+k)%total
                nrow=nin//n
                ncol=nin%n
                ans[nrow][ncol]=grid[i][j]
        return ans