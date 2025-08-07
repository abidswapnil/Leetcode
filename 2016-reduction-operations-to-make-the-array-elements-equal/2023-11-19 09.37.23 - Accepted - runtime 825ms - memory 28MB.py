class Solution:
    def reductionOperations(self, nums: List[int]) -> int:
      nu = list(set(nums))
      nu.sort(reverse=True)
      
      f, c, curr, prev = {}, 0, 0, 0
      
      for n in nums:
        f[n] = f.get(n, 0) + 1
    
      for i in range(len(f)-1):
        curr = f[nu[i]] + prev
        c += curr
        prev = curr
      
      return c