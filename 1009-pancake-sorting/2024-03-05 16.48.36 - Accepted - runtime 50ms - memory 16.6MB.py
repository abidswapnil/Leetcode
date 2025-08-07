class Solution:
    def pancakeSort(self, arr: List[int]) -> List[int]:
      num, l = sorted(arr), len(arr)
      ans = []
            
      while l > 1:
        i = 0
        while i < l:
          if num[l-1] == arr[i] and i < l-1:
            arr = arr[:i+1][::-1] + arr[i+1:]
            arr = arr[:l][::-1] + arr[l:]
            ans.extend([i+1, l])
          i += 1
        l -= 1
      return ans