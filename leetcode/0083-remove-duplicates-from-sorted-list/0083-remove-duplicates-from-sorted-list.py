# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if not head or head.next is None:
            return head
        h=i=head
        j=head.next
        c=1
        while j is not None:
            if i.val==j.val:
                j=j.next
            else:
                i.next=j
                i=i.next
                j=j.next
                c+=1
        h1=ptr=h
        i=1
        while i<c and ptr:
            ptr=ptr.next
            i+=1
        ptr.next=None
        return h1

        