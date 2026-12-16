# Last updated: 12/16/2026, 11:42:13 AM
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if target in set(nums):
            return nums.index(target)
        return -1