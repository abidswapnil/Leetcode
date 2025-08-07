class Solution:
  def findNumbers(self, nums: list[int]) -> int:
    c = 0
    for num in nums:
      c +=1 if not len(list(str(num))) % 2 else 0
    
    return c

s = Solution()
print(s.findNumbers( nums = [555,901,482,1771]))