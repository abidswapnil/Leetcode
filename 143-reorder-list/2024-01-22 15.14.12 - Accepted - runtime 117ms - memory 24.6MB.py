# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """
        res, j = [], 0
        start = curr = head

        while curr:
          res.append(curr.val)
          curr = curr.next

        for i in range(1, len(res), 2):
          res.insert(i, res[-1])
          res.pop()

        while start:
          start.val = res[j]
          start = start.next
          j += 1

        return head  




        