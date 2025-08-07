class Solution:
  def xorOperation(self, n: int, start: int) -> int:
    xor_res = 0
    
    nums = [start + 2 * i for i in range(n)]
    for num in nums:
      xor_res ^=num
    
    return xor_res

s = Solution()
print(s.xorOperation(n = 4, start = 3))