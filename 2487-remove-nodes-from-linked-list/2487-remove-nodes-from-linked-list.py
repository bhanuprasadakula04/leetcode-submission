# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNodes(self, head: ListNode | None) -> ListNode | None:
        stack=[]
        curr=head
        while curr!=None:
            while stack and stack[-1].val<curr.val:
                stack.pop()
            stack.append(curr)
            curr=curr.next
        dummy=ListNode(0)
        tail=dummy
        for val in stack:
            tail.next=val
            tail=tail.next
        tail.next=None
        return dummy.next
