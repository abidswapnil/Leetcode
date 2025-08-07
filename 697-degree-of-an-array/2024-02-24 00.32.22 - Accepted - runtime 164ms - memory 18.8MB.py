class Solution:
    def findShortestSubArray(self, nums: List[int]) -> int:
      dic, ans = defaultdict(list), float('inf')
      
      for i in range(len(nums)): dic[nums[i]] += [i]
      mx = max([len(vals) for k,vals in dic.items()])
      
      for k, v in dic.items():
        if len(v) == mx: ans = min(ans, v[-1]-v[0]+1)
        
      return ans