class Solution(object):

  def sortedSquares(self, nums):
    return sorted([num**2 for num in nums])

s = Solution()
print(s.sortedSquares(nums=[-4, -1, 0, 3, 10]))
