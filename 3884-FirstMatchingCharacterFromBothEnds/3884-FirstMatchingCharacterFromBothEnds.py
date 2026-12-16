# Last updated: 12/16/2026, 11:29:41 AM
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        n=len(s)
        if n%2==0:
            l=n//2
        else:
            l=n//2+1
        for i in range(l):
            j=n-i-1
            if s[i]==s[j]:
                return i
        return -1