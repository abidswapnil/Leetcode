class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
      arr1, arr2 = [], []
      
      for n in range(len(nums)):
        if arr1 and arr2:
          if arr1[-1] > arr2[-1]: arr1 += [nums[n]]
          else: arr2 += [nums[n]]
        else:
          if n%2: arr2 += [nums[n]]
          else: arr1 += [nums[n]]
          
      return arr1 + arr2