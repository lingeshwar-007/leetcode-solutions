# Last updated: 12/16/2026, 11:40:24 AM
class Solution:
    def reverseWords(self, s: str) -> str:
        a=s.strip()
        a=a.split()
        m=""
        for i in range(len(a)-1,0,-1):
            m+=a[i]+" " 
        m+=a[0]
        return m