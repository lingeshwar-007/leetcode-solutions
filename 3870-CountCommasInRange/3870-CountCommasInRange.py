# Last updated: 12/16/2026, 11:29:56 AM
class Solution:
    def countCommas(self, n: int) -> int:
        count=0
        for i in range(1,n+1):
            if i>=1000:
                count+=1
        return count