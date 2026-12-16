# Last updated: 12/16/2026, 11:40:04 AM
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        s=set()
        for i in nums:
            if i in s:
                return True            
            s.add(i)    
        return False