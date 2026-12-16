# Last updated: 12/16/2026, 11:40:41 AM
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n=len(s)
        dp=[False]*(n+1)
        dp[0]=True
        maxi=max(map(len,wordDict)) 
        for i in range(1,n+1):
            for j in range(i-1,max(i-maxi-1,-1),-1):
                if dp[j] and s[j:i] in wordDict:
                    dp[i]=True
                    break
        return dp[n]