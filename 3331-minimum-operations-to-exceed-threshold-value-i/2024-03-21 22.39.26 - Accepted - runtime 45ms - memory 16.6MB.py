class Solution:
    def minOperations(self, nums: List[int], k: int) -> int:
        nums.sort()
        ans = 0
        
        while nums[ans] < k:
          ans += 1
        return ans  