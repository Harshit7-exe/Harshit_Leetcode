# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        if not head: return None
        dummy = ListNode 
        dummy.next = head

        new_head = dummy
        cur = dummy.next
        while cur:
            dup = False
            while cur.next and cur.val == cur.next.val:
                cur = cur.next
                dup = True
            if not dup:
                new_head.next = cur
                new_head = cur

            cur = cur.next
        if dup: new_head.next = None
        return dummy.next


