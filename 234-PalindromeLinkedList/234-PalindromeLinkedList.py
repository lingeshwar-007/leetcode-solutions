# Last updated: 12/16/2026, 11:39:46 AM
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        ans=[]
        while head:
            ans.append(head.val)
            head=head.next
        
        return ans==ans[::-1]