class Solution:
    def numberOfChild(self, n: int, k: int) -> int:
      i = 0
      while k:
        if i < n - 1:
          i += 1
          k -= 1
        else:
          while k and i:
            i -= 1
            k -= 1
      return i