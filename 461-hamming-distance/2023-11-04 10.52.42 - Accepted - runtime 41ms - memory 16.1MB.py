class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
      X, Y, c = bin(x)[2:], bin(y)[2:], 0
      d = max(len(X), len(Y)) - min(len(X), len(Y))
      
      if len(X) < len(Y):
        X  = '0'*d + X
      else:
        Y = '0'*d + Y
        
      for i, j in zip(X, Y):
        if i != j:
          c +=1
      
      return c 