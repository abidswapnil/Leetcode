class Solution:
    def minFlips(self, target: str) -> int:
      s, f, op = '0'*len(target), 0, 0

      for i in range(len(s)):
        if f%2:
          if s[i] == target[i]:
            f += 1
            op += 1
        else:
          if s[i] != target[i]:
            f += 1
            op += 1
      return op