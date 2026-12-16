# Last updated: 12/16/2026, 11:30:44 AM
class Solution:
    def checkDivisibility(self, n: int) -> bool:
        orl=n 
        dsum=0
        dproduct=1
        while n>0:
            d=n%10
            dsum+=d
            dproduct*=d
            n//=10
        div=dsum+dproduct
        return orl%div==0
        