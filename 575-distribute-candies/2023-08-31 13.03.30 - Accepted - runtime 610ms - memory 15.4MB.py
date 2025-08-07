class Solution(object):
  def distributeCandies(self, candyType):
    recommended = len(candyType) // 2
    type = len(set(candyType))

    return min(recommended, type)

s= Solution()
print(s.distributeCandies(candyType = [6,6,6,6]))