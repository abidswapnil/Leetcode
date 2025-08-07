class Solution:
    def mergeSimilarItems(self, items1: List[List[int]], items2: List[List[int]]) -> List[List[int]]:
      items1.sort()
      items2.sort()
      
      res, stack = sorted(items1 + items2), []
      
      for i in range(len(res)):
        if stack and stack[-1][0] == res[i][0]:
          stack[-1][1] += res[i][1]
        else: stack.append(res[i])
        
      return stack