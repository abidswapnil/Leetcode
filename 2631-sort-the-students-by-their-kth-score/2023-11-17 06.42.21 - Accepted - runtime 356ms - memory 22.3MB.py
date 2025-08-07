class Solution:
    def sortTheStudents(self, score: List[List[int]], k: int) -> List[List[int]]:
      res = sorted(score, reverse=True, key=lambda x:x[k])
      return res