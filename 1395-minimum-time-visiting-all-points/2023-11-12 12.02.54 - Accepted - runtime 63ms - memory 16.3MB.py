class Solution:
    def minTimeToVisitAllPoints(self, points: List[List[int]]) -> int:
      t = 0
      for i in range(1, len(points)):
        d, s = points[i], points[i-1]
        if d[0] == s[0]:
          t += abs(d[1] - s[1])
        elif d[1] == s[1]:
          t += abs(d[0] - s[0])
        else:
          a = max(abs(d[0] - s[0]), abs(d[1] - s[1]))
          b = min(abs(d[0] - s[0]), abs(d[1] - s[1]))
          
          t += b + abs(a-b)
          
      return t 