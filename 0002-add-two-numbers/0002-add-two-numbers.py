# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        curr=dummy
        carry=0
        while l1!=None or l2!=None or carry!=0:
            summ=carry
            if l1:
                summ+=l1.val
                l1=l1.next
            if l2:
                summ+=l2.val
                l2=l2.next
            carry=summ//10
            curr.next=ListNode(summ%10)
            curr=curr.next
        return dummy.next