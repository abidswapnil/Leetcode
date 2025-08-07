class Solution:
    def minOperationsToMakeMedianK(self, nums: List[int], k: int) -> int:
      nums.sort()
      mid, ans = len(nums)//2, 0
      
      i = mid if k > nums[mid] else 0
      j = mid+1 if not i else len(nums)
      
      while i < j:
        if nums[i] > k and k < nums[mid] or nums[i] < k and k > nums[mid]: 
          ans += abs(nums[i] - k)
        i += 1
        
      return ans