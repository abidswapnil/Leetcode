class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
      matrix[:] = [list(x)[::-1] for x in zip(*matrix)]
      return matrix  