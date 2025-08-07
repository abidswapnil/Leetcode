class Solution:
    def maxWidthOfVerticalArea(self, points: List[List[int]]) -> int:
        points.sort()
        prev = points[0][0]
        ans = 0

        for i in range(1, len(points)):
          ans = max(ans, points[i][0]-prev)
          prev = points[i][0]

        return ans     