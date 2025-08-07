class Solution:
  def getMinDistance(self, nums: list[int], target: int, start: int) -> int:
    mini = float('inf')
    for i, j in enumerate(nums):
      if j == target:
        mini = min(mini, abs(i-start))
        
    return mini

s = Solution()
print(s.getMinDistance(nums = [1,2,3,4,5], target = 5, start = 3))