class Solution:
    def minOperations(self, nums: List[int]) -> int:
      c = Counter(nums)
      p = c.copy()
      steps = 0
      
      for k in c:
        if c[k] >= 2:
          div, rem = divmod(c[k], 3)
          if rem >= 2:
            steps += div + rem//2
          else:
            steps += div + rem
        
        else:
          return -1
        c[k] = 0
        
        if not c[k]:
          p.pop(k)
      return steps