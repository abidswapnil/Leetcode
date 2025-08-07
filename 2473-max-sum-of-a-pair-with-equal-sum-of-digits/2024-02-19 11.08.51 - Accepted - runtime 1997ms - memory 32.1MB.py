class Solution:
    def maximumSum(self, nums: List[int]) -> int:
      sameDigiSum = []
      
      for n in nums:
        summ = 0
        if n < 10: summ += n
        while n//10 :
          summ += n%10
          n //=10
          if n < 10:
            summ += n
            break
        sameDigiSum += [summ]
      
      map = defaultdict(list)
      for i in range(len(sameDigiSum)):
        map[sameDigiSum[i]] = map.get(sameDigiSum[i], []) + [nums[i]]
      
      max_sum = -1
      for k, v in map.items():
        if len(v) > 1:
          max_sum = max(max_sum, sum(sorted(v)[-2:]))
        
      return max_sum