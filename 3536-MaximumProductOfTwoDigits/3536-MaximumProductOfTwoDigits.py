# Last updated: 12/16/2026, 11:30:59 AM
class Solution:
    def maxProduct(self, n: int) -> int:
        st=str(n)
        li=[]
        for i in st:
            li.append(int(i))
        li.sort()
        return li[len(li)-1]*li[len(li)-2]