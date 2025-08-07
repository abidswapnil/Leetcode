class Solution:
    def kItemsWithMaximumSum(self, numOnes: int, numZeros: int, numNegOnes: int, k: int) -> int:
      res = [1]*numOnes + [0]*numZeros + [-1]*numNegOnes
      s = 0
      
      for i in range(k):
        s += res[i]
      
      return s