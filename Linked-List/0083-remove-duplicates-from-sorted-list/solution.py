# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        unique = set()
        curr = head
        temp = curr
        while curr!=None:
            if curr.val not in unique:
                unique.add(curr.val)
                temp=curr
                curr=curr.next
            else:
                temp.next=curr.next
                curr=curr.next
        return head
