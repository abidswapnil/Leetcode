class Solution:
    def removeTrailingZeros(self, num: str) -> str:
      n = str(int(num))[::-1]
      return str(int(n))[::-1]