# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        gp = dummy

        while True:
            kth = self.getKth(gp, k)
            if not kth:
                break
            gn = kth.next

            prev, curr = kth.next, gp.next
            while curr != gn:
                t = curr.next
                curr.next = prev
                prev = curr
                curr = t
            
            t = gp.next
            gp.next = kth
            gp = t
        return dummy.next

    def getKth(self, h, k):
        while h and k>0:
            h = h.next
            k -= 1
        return h
        


