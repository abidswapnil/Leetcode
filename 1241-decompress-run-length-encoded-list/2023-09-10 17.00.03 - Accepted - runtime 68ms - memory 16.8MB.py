class Solution:
  def decompressRLElist(self, nums: list[int]) -> list[int]:
    
    res = []
    
    for i in range(0, len(nums), 2):
      freq, val = [nums[i], nums[i+1]]
      res += [val]* freq
      
    return res
  

s = Solution()
print(s.decompressRLElist(nums = [1,1,2,3]))