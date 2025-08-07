class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
      hmap = {0:1}
      summ = 0
      ans = 0
          
      for i in range(len(nums)):
        summ += nums[i]

        if summ - k in hmap:
          ans += hmap[summ-k]
         
        hmap[summ] = hmap.get(summ , 0) + 1
        
        
      
      return ans