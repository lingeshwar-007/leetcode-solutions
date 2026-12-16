# Last updated: 12/16/2026, 11:30:38 AM
class Solution:
    def processStr(self, s: str) -> str:
        m=""
        for i in s:
            if i.isalpha():
                m+=i
            elif i=="#":
                m=m+m
            elif i=="%":
                m=m[::-1]
            else:
                m=m[:-1]
        return m