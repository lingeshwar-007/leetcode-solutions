# Last updated: 1/1/2027, 10:44:24 PM
1# The isBadVersion API is already defined for you.
2# def isBadVersion(version: int) -> bool:
3
4class Solution:
5    def firstBadVersion(self, n):
6        low=1
7        high=n
8        while low<high:
9            mid=low+(high-low)//2
10            if isBadVersion(mid):
11                high=mid
12            else:
13                low=mid+1
14        return low