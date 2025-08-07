class Solution(object):
  def distributeCandies(self, candyType):
    
    return min(len(candyType) // 2, len(set(candyType)))

s= Solution()
print(s.distributeCandies(candyType = [6,6,6,6]))