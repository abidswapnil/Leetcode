class Solution:
  def smallerNumbersThanCurrent(self, nums: list[int]) -> list[int]:
    c = 0
    o = []
    for num in nums:
      for n in nums:
        if n < num:
          c +=1
      o.append(c)
      c = 0
    return o
  
s = Solution()
print(s.smallerNumbersThanCurrent(nums = [7,7,7,7]))