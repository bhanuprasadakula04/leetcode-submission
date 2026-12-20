# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        seen={}
        curr=head
        while curr:
            seen[curr.val]=seen.get(curr.val,0)+1
            curr=curr.next
        dummy=ListNode(0)
        tail=dummy
        for val,cnt in seen.items():
            if cnt==1:
                tail.next=ListNode(val)
                tail=tail.next
        return dummy.next