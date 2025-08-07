class Solution:
    def semiOrderedPermutation(self, nums: List[int]) -> int:
      l = len(nums)
      s, e, m = nums.index(1), nums.index(l), l - 1
      
      if s > e:
        swap = s-e
        s = e
        e += 1
        
        return swap + s + m - e
      
      return s + m - e
      