class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
      arr.sort()
      mini = float('inf')
      res = []

      for i in range(len(arr)-1):
        mini = min(mini, arr[i+1]-arr[i])

      for j in range(len(arr)-1):
        if arr[j+1]-arr[j] == mini:
          res.append([arr[j], arr[j+1]])

      return res    
        