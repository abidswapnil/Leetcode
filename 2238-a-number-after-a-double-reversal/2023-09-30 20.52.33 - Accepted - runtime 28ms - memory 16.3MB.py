class Solution:
    def isSameAfterReversals(self, num: int) -> bool:
      if not num % 10 and num > 0: return False
      return True  