class Solution:
  def sumOfUnique(self, nums: list[int]) -> int:
    stack, bin = [], []

    for n in nums:
      if n not in stack:
        stack.append(n)
      else: bin.append(n)
    
    diff = set(stack) - set(bin)
    
    return sum(list(diff))

s = Solution()
print(s.sumOfUnique(nums = [1,2,3,2]))