# Last updated: 12/16/2026, 11:29:43 AM
class Solution:
    def uniformArray(self, nums1: List[int]) -> bool:
        n=min(nums1)
        if n%2==1:
            return True
        else:
            for num in nums1:
                if num%2==1:
                    return False 
        return True