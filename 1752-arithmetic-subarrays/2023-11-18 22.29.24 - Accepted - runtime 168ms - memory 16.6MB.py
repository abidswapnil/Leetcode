class Solution:
    def checkArithmeticSubarrays(self, nums: List[int], l: List[int], r: List[int]) -> List[bool]:
      ans = []
      
      def isArithmetic(arr):
        prev, curr = None, None
        for j in range(1, len(arr)):
          curr = arr[j] - arr[j-1]
          if prev is not None and prev != curr:
            return False
          prev = curr
        return True
      
      for i in range(len(l)):
        n = sorted(nums[l[i]:r[i]+1])
        ans.append(isArithmetic(n))
      
      return ans