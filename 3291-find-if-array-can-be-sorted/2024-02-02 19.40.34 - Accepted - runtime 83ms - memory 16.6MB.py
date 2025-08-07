class Solution:
    def canSortArray(self, nums: List[int]) -> bool:
      if sorted(nums) == nums: return True
      bits = [bin(x).count('1') for x in nums]
      prev, ind, res= None, None, []
      
      for i in range(len(nums)):
        if prev and prev != bits[i]:
          if ind: res += sorted(nums[ind:i])
          else: res += sorted(nums[:i])
          ind = i
        prev = bits[i]
      
      res += sorted(nums[ind:])
      
      return res == sorted(nums)
