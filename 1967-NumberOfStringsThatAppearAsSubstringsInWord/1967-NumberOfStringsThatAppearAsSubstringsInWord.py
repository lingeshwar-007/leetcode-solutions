# Last updated: 12/16/2026, 11:34:41 AM
class Solution:
    def numOfStrings(self, patterns: List[str], word: str) -> int:
        co=0
        for i in patterns:
            if i in word:
                co+=1
        return co