# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeInBetween(self, list1: ListNode, a: int, b: int, list2: ListNode) -> ListNode:
        new_list = curr = None
        l1, l2 = [], []

        while list1 is not None:
          l1.append(list1.val)
          list1 = list1.next

        while list2 is not None:
          l2.append(list2.val)
          list2 = list2.next

        l1 = l1[:a] + l2 + l1[b+1:]

        for val in l1:
          new_node = ListNode(val)
          if curr is None:
            curr = new_node
            new_list = curr
          else:
            curr.next = new_node
            curr = curr.next

        return new_list          

