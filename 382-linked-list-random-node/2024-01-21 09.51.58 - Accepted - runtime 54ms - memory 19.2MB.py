# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:

    def __init__(self, head: Optional[ListNode]):
      self.head = head
      self.hed = []
        

    def getRandom(self) -> int:
        while self.head is not None:
          self.hed.append(self.head.val)
          self.head = self.head.next
        return random.choice(self.hed)


# Your Solution object will be instantiated and called as such:
# obj = Solution(head)
# param_1 = obj.getRandom()