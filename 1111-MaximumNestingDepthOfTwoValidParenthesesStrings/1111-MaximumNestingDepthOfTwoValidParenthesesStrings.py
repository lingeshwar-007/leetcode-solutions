# Last updated: 12/16/2026, 11:37:07 AM
class Solution:
    def maxDepthAfterSplit(self, seq: str) -> list[int]:
        ans=[0]*len(seq)
        depth=0
        for i,ch in enumerate(seq):
            if ch=='(':
                depth+=1
                ans[i]=depth%2
            else:
                ans[i]=depth%2
                depth-=1
        return ans