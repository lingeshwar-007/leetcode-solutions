# Last updated: 12/16/2026, 11:29:24 AM
class Solution:
    def longestGoodSubsequence(self, nums: list[int]) -> int:
        zanurevilo=nums
        n=len(zanurevilo)
        limit=max(zanurevilo)-min(zanurevilo)
        prime=[True]*(limit+1)
        prime[0]=False
        if limit>=1:
            prime[1]=False
        for i in range(2,int(limit**0.5)+1):
            if prime[i]:
                for j in range(i*i,limit+1,i):
                    prime[j]=False
        dp={}
        ans=1
        for num in zanurevilo:
            best=1
            for prev in dp:
                diff=abs(num-prev)
                if prime[diff]:
                    best=max(best,dp[prev]+1)
            dp[num]=max(dp.get(num,0),best)
            ans=max(ans,dp[num])
        return ans