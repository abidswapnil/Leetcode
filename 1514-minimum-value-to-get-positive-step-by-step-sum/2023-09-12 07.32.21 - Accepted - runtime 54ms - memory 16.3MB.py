class Solution:
  def minStartValue(self, nums: list[int]) -> int:
    startValue = 1
    sum = startValue
    flag = 0
    while not flag:
      red = 0
      for num in nums:
        sum = sum + num
        if sum <= 0:
          startValue += 1
          sum = startValue
          red = 1
          break
      flag = 0 if red else 1
      
    return startValue
s = Solution()
print(s.minStartValue(nums = [-3,2,-3,4,2]))