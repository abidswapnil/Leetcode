class Solution:
  def constructRectangle(self, area):
    l = []

    if area  <=1:
      return [area, area]

    for i in range(1, area):
      if area % i == 0:
        l.append([area // i, i])

    mid = len(l) // 2
    return l[mid]

s = Solution()
print(s.constructRectangle(area=0))
