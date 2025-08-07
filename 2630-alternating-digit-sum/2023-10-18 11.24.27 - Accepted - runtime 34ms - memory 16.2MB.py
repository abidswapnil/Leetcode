class Solution:
    def alternateDigitSum(self, n: int) -> int:
      s, num = 0, str(n)
      
      for i in range(len(num)):
        if i % 2: s -= int(num[i])
        else: s += int(num[i])
      
      return s