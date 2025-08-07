class Solution:
    def isFascinating(self, n: int) -> bool:
      num = str(n) + str(2*n) + str(3*n)
      return ''.join(sorted(num)) == "123456789"