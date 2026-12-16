# Last updated: 12/16/2026, 11:31:14 AM
class Solution:
    def pathExistenceQueries(self, n: int, nums: List[int], maxDiff: int, queries: List[List[int]]) -> List[bool]:
        component=[0]*n
        comp=0 
        for i in range(1, n):
            if nums[i]-nums[i-1]>maxDiff:
                comp+=1
            component[i]=comp
        return [component[u]==component[v] for u, v in queries]