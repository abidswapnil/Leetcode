class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
      m = {}
      tmp = [i for i in range(len(points))]
      ans = []
      
      for i in range(len(points)):
        x, y = points[i][0], points[i][1]
        m[i] = (x**2 + y**2)**0.5
      
      res = sorted(tmp, key=lambda j:m[j])
      for j in res:
        ans.append(points[j])
      
      return ans[:k]