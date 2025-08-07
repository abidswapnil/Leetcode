class Solution:
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
      lst = sorted(y for x in matrix for y in x)
      return lst[k-1]