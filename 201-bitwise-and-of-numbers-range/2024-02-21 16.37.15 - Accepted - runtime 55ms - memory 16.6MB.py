class Solution:
    def rangeBitwiseAnd(self, left: int, right: int) -> int:
      left, right = bin(left)[2:], bin(right)[2:]
      x = min(left,right).zfill(len(max(left, right)))
      y = max(left,right).zfill(len(min(left, right)))
      
      res = ''
      for i in range(len(x)):
        if x[i] != y[i]:
          res += '0'*(len(x)-i)
          break
        else: res += x[i]
      
      return int(res, 2)