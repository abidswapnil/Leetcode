class Solution:
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
      map = {x:0 for x in divisors}
      unique = sorted(set(divisors))
      
      for d in unique:
        for n in nums:
          if not n % d:
            map[d] = map.get(d, 0) + 1
      
      maxi = max(map.values())
      
      for j in unique:
        if map[j] == maxi: return j