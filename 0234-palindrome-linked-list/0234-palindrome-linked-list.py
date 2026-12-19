# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        slow=head
        fast=head
        while fast!=None and fast.next!= None:
            slow=slow.next
            fast=fast.next.next
        prev=None
        while slow!=None:
            next=slow.next
            slow.next=prev
            prev=slow
            slow=next
        while prev!=None:
            if head.val != prev.val:
                return False
            head=head.next
            prev=prev.next
        return True
        