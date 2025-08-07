class Solution:
    def checkValid(self, matrix: List[List[int]]) -> bool:
      n = len(matrix)
      s = n*(n+1)//2
      
      transposed = [list(row) for row in zip(*matrix)]
      
      if all([sum(x)==s and len(set(x)) == n for x in matrix]):
        return all([sum(x)==s and len(set(x)) == n for x in transposed])
      
      return False