# Last updated: 12/16/2026, 11:33:45 AM

class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:
        pos = {}
        for i in range(len(nums)):
            pos[nums[i]] = i
        for a, b in operations:
            idx = pos[a]
            nums[idx] = b
            pos[b] = idx
            del pos[a]
        return nums
