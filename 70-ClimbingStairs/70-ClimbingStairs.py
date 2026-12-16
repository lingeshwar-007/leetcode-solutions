# Last updated: 12/16/2026, 11:41:32 AM
class Solution:
    def climbStairs(self, n: int) -> int:
        if n<=1:
            return 1
        else:
            dp=[0]*(n+1)
            dp[0],dp[1]=1,1
            for i in range(2,n+1):
                dp[i]=dp[i-1]+dp[i-2]
            return dp[n]