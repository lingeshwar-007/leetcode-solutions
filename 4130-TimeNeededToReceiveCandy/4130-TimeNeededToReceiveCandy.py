# Last updated: 12/16/2026, 11:29:02 AM
class Solution:
    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
        count=0
        child=numChildren+1
        while child>0:
            adult=min(numAdults,4)
            children=min(child,8)
            
            extadu=4-adult
            extchild=8-children
            
            serchild=min(child,8+extadu)
            seradult=min(numAdults,4+extchild)

            if serchild==child:
                return count
                
            child-=serchild
            numAdults-=seradult
            count+=5
        return count