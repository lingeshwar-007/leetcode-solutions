# Last updated: 12/16/2026, 11:42:28 AM
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        while val in nums:
            nums.remove(val)
        a=[]
        a.extend(nums)
        return len(a)