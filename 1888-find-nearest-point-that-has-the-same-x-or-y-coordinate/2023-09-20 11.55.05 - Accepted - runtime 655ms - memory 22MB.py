class Solution:
  def nearestValidPoint(self, x: int, y: int, points: list[list[int]]) -> int:
    
    valids = [p for p in points if p[0] == x or p[1] == y]
    if valids:
      min_dist = min([abs(v[0] - x) + abs(v[1] - y) for v in valids]) if valids else -1
      for v in valids:
        if abs(v[0] - x) + abs(v[1] - y) == min_dist:
          return points.index(v)
      return -1
    return -1
    
    
s = Solution()
print(s.nearestValidPoint( x = 1, y = 1, points = [[1,1],[1,1]]))