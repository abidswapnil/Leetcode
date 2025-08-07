class Solution:
  def getConcatenation(self, nums: list[int]) -> list[int]:
    return nums + nums
    
s = Solution()
print(s.getConcatenation(nums=[1,3,2,1]))