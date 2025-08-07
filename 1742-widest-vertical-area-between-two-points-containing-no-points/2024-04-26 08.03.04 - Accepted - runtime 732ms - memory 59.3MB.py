class Solution:
    def maxWidthOfVerticalArea(self, points: List[List[int]]) -> int:
        points.sort(reverse=True)
        prev = points[0][0]
        ans = 0

        for i in range(1, len(points)):
          ans = max(ans, prev - points[i][0])
          prev = points[i][0]

        return ans     