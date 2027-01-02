# Last updated: 1/2/2027, 4:09:41 PM
1class Solution:
2    def secondHighest(self, s: str) -> int:
3        digits=set()
4
5        for i in s:
6            if i.isdigit():
7                digits.add(int(i))
8
9        arr=sorted(digits,reverse=True)
10
11        if len(arr)<2:
12            return -1
13
14        return arr[1]