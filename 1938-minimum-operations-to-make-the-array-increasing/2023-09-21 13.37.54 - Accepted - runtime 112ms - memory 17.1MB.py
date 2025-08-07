class Solution:
  def minOperations(self, nums: list[int]) -> int:
    stack, c = [], 0
    for n in nums:
      if stack and stack[-1] >= n:
        if stack[-1] == n:
          c += 1
          n +=1
        else:
          diff = stack[-1] - n
          c += diff + 1
          n += diff + 1
      stack.append(n)
    return c


s = Solution()
print(s.minOperations(nums=[4,6,4,4,8,5,1,7,9]))
