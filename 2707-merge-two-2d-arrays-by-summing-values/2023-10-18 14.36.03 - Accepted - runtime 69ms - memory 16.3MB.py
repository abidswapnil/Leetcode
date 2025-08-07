class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
      nums = sorted(nums1 + nums2)
      
      i = 0
      while i < len(nums)-1:
        if nums[i][0] == nums[i+1][0]:
          nums[i][1] += nums[i+1][1]
          nums.pop(i+1)
        i +=1
    
      return nums