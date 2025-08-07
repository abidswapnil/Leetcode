class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
      i = 1
      while i:
        if not i%n and not i%2: return i
        i +=1