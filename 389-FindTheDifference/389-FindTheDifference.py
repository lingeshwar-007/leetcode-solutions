# Last updated: 12/16/2026, 11:39:13 AM
class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        v=0
        for i in s+t:
            v^=ord(i)
        return chr(v)