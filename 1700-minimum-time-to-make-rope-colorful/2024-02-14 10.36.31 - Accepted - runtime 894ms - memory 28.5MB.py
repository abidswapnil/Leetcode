class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
      ans, stack = 0, []
      
      for i in range(1, len(colors)):
        stack += [neededTime[i - 1]]
        if colors[i - 1] != colors[i]:
          ans += sum(sorted(stack)[:-1])
          stack = []
      
      stack += [neededTime[-1]]
      ans += sum(sorted(stack)[:-1])
      
      return ans

        