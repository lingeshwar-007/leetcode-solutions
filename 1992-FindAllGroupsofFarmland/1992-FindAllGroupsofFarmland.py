# Last updated: 12/16/2026, 12:18:37 PM
1class Solution:
2    def findFarmland(self, land: List[List[int]]) -> List[List[int]]:
3        m,n=len(land),len(land[0])
4        ans=[]
5        for i in range(m):
6            for j in range(n):
7                if (land[i][j]==0
8                        or (i>0 and land[i-1][j]==1)
9                        or (j>0 and land[i][j-1]==1)):
10                    continue
11                r,c=i,j
12                while r+1<m and land[r+1][j]==1:
13                    r+=1
14                while c+1<n and land[i][c+1]==1:
15                    c+=1
16                ans.append([i,j,r,c])
17        return ans