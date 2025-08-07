class Solution:
    def minCost(self, colors: str, neededTime: List[int]) -> int:
      ans, stack, res = [], [], 0
      
      for i in range(1, len(colors)):
        if colors[i-1] != colors[i]:
          stack += [neededTime[i-1]]
          ans += [stack]
          stack = []
        else:
          stack += [neededTime[i - 1]]
      stack += [neededTime[-1]]
      ans += [stack]
      
      for j in range(len(ans)):
        res += sum(sorted(ans[j])[:-1])
        
      return res

#  [a, a, a, b, b, b, a, b, b, b, b] 
#  [2, 5, 10,7, 5, 3, 5, 5, 4, 8, 1] 
#  [a, b, b, a, b, b, b, b]   

        