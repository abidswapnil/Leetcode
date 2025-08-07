class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
      X, Y, c = bin(x)[2:], bin(y)[2:], 0
      mx= max(len(X), len(Y))
      A, B = X.zfill(mx), Y.zfill(mx)
        
      for i, j in zip(A, B):
        if i != j:
          c +=1
      
      return c 