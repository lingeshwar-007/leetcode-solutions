# Last updated: 12/31/2026, 10:35:27 PM
1class Solution:
2    def findCenter(self, edges: list[list[int]]) -> int:
3        if edges[0][0]==edges[1][0] or edges[0][0]==edges[1][1]:
4            return edges[0][0]
5        return edges[0][1]