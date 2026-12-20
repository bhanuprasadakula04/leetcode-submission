# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def pairSum(self, head: ListNode | None) -> int:
        slow=head
        fast=head
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next.next
        prev=None
        while slow!=None:
            next=slow.next

            slow.next=prev
            prev=slow
            slow=next
        ans=0
        while prev!=None:
            ans=max(ans,head.val+prev.val)
            head=head.next
            prev=prev.next
        return ans