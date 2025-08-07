class Solution:
    def subarraysDivByK(self, nums: List[int], k: int) -> int:
      hmap = {0:1}
      ans = 0
      summ = 0

      for num in nums:
        summ += num
        mod = summ % k 

        if mod < 0:
          mod += k

        if mod in hmap:
          ans += hmap[mod]

        hmap[mod] = hmap.get(mod, 0) + 1    

      return ans    
        