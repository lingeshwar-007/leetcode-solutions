# Last updated: 12/16/2026, 11:37:32 AM
class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        dp=[[float('inf')]*len(matrix[0]) for _ in range(len(matrix))]
        for i in range(len(matrix[0])):
            dp[0][i]=matrix[0][i]
        for i in range(1,len(matrix)):
            for j in range(len(matrix)):
                if j>0 and j<len(matrix)-1:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j-1],dp[i-1][j+1])
                elif j>0:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j-1])
                elif j<len(matrix)-1:
                    dp[i][j]=matrix[i][j]+min(dp[i-1][j],dp[i-1][j+1])
        return min(dp[len(dp)-1])