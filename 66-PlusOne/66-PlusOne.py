# Last updated: 12/16/2026, 11:41:42 AM
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        m=0
        for i in digits:
            m=(m*10)+i
        m+=1
        m=[int(ch) for ch in str(m)]
        return m