# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        smalldummy=ListNode(0)
        largedummy=ListNode(0)
        small=smalldummy
        large=largedummy
        curr=head
        while curr!=None:
            if curr.val<x:
                small.next=curr
                small=small.next
            else:
                large.next=curr
                large=large.next
            curr=curr.next
        small.next=largedummy.next
        large.next=None
        return smalldummy.next