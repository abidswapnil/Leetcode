class Solution:
    def minOperations(self, nums: List[int]) -> int:
      c = Counter(nums)
      steps = 0
      
      for k in c:
        if c[k] >= 2:
          div, rem = divmod(c[k], 3)
          steps += div
          if rem >= 2:
            steps += rem//2
          else:
            steps += rem
        else:
          return -1

      return steps