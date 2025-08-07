class Solution:
  def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
    target = []
    for n, i in zip(nums, index):
      target.insert(i, n)
    
    return target
    
s = Solution()
print(s.createTargetArray(nums = [1,2,3,4,0], index = [0,1,2,3,0]))