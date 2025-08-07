class Solution:
    def sortEvenOdd(self, nums: List[int]) -> List[int]:
      o, e = [], []
      l = len(nums)

    
      for i in range(len(nums)):
        if not i%2:
          e.append(nums[i])
        else: o.append(nums[i])
      
      nums.clear()
      for i,j in zip(sorted(e), sorted(o, reverse=True)):
        nums.append(i)
        nums.append(j)
      if l % 2: nums.append(sorted(e)[-1])
      
      return nums