class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
      mx = max(len(num1), len(num2))
      n1, n2 = num1.zfill(mx)[::-1], num2.zfill(mx)[::-1]
      s = ''
      temp = 0
      for i, j in zip(n1, n2):
        x = int(i) + int(j) + temp
        if x >= 10:
          temp = 1
          s += str(x)[1]
        else:
          s += str(x)
          temp = 0
      
      return (s+str(temp))[::-1] if temp else s[::-1]