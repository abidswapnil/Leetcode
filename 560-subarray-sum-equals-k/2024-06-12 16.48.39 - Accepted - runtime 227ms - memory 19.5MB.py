class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
      hmap = {0:1}
      summ = 0
      ans = 0
          
      for i in range(len(nums)):
        summ += nums[i]

        ans += hmap.get(summ-k, 0)
         
        hmap[summ] = hmap.get(summ , 0) + 1
        
        
      return ans