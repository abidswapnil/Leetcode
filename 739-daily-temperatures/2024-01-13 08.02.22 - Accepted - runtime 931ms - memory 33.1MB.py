class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
      temp, stack = [0 for _ in range(len(temperatures))], []
      
      for i, j in enumerate(temperatures):
        while stack and stack[-1][0] < j:
          temp[stack[-1][1]] = i - stack[-1][1]
          stack.pop()
        
        stack.append([j, i])
        
      return temp