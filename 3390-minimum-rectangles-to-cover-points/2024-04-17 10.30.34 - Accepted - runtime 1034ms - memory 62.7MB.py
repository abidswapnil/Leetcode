class Solution:
    def minRectanglesToCoverPoints(self, points: List[List[int]], w: int) -> int:
      points.sort()
      ans = 1
      curr = points[0][0]

      for i in range(1, len(points)):
        if points[i][0] - curr > w:
          ans += 1
          curr = points[i][0]

      return ans