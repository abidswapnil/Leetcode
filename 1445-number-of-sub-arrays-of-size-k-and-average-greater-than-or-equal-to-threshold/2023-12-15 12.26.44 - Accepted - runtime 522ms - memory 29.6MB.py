class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
      cnt, i, prev = 0, 0, None
      res = sum(arr[i:i+k])
      
      while i <= len(arr)-k:
        if prev:
          res = res-prev+arr[i+k-1]
        if res // k >= threshold:
          cnt += 1
        prev = arr[i]
        
        i += 1
        
      return cnt