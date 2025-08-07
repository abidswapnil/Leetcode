class Solution:
    def minimumAbsDifference(self, arr: List[int]) -> List[List[int]]:
      arr.sort()
      mini = arr[1] - arr[0]
      res = [[arr[0], arr[1]]]

      for i in range(1, len(arr)-1):
        if arr[i+1] - arr[i] < mini:
          mini = arr[i+1] -arr[i]  
          res = [[arr[i],arr[i+1]]] 
        elif arr[i+1] - arr[i] == mini:
          res.append([arr[i],arr[i+1]]) 

      return res    
        