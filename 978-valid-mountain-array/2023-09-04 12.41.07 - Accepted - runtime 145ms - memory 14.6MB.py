class Solution(object):
  def validMountainArray(self, arr):
    l = len(arr)
    idx = arr.index(max(arr))
    pattern = True
    
    prev = None
    c = 0
    
    for i in range(len(arr)):
      if prev is not None:
        if arr[i] == prev:
          c+=1
      prev = arr[i]
      
    if idx != 0 and idx != l-1:
       pattern &=  sorted(arr[0:idx+1]) == arr[0:idx+1]
       pattern &= sorted(arr[idx:])[::-1] == arr[idx:]
       
    else: pattern = False
    
    return c == 0 and pattern
    
    
    
s = Solution()
print(s.validMountainArray(arr = [0,1,2,2,0]))