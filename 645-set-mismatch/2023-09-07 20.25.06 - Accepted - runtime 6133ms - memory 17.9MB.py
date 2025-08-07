class Solution:
  def findErrorNums(self, nums: list[int]) -> list[int]:
    
    ideal = [num for num in range(1, len(nums) + 1)]
    stack, arr = [], []
    
    for num in nums:
      if num not in stack:
        stack.append(num)
      else: arr.append(num)
      
    for n in ideal:
      if n not in stack:
        arr.append(n)
    
    return arr

s = Solution()
print(s.findErrorNums(nums=[1,2,2,4]))



