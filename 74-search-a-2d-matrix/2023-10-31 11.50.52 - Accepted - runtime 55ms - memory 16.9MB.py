class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
      for r in matrix:
        if target in r:
          return True
      return False