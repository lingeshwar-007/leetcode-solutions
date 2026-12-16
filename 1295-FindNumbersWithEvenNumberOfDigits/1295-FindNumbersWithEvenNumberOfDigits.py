# Last updated: 12/16/2026, 11:36:20 AM
class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        c=0
        for i in nums:
            if len(str(i))%2==0:
                c+=1
        return c