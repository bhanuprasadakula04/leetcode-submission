# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next or k==0:
            return head
        l=1
        curr=head
        while curr.next:
            curr=curr.next
            l+=1
        k=k%l
        if k==0:
            return head
        curr.next=head
        steps=l-k
        newcurr=head
        for _ in range(1,steps):
            newcurr=newcurr.next
        newhead=newcurr.next
        newcurr.next=None
        return newhead