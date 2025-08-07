class Solution:
  def canFormArray(self, arr: list[int], pieces: list[list[int]]) -> bool:
    dest, allExist = [], True
    
    if len(pieces) == 1:
      return pieces[0] == arr
    
    for i in range(len(pieces)):
      dest += pieces[i]
    
    allExist = sorted(arr) == sorted(dest)
    
    if allExist:
      for p in pieces:
        if len(p) > 1:
          for i in range(len(p) - 1):
            if arr.index(p[i + 1]) - arr.index(p[i]) != 1:
              return False
        elif p[0] in arr:
          continue

      return True
    
    return False

s = Solution()
print(s.canFormArray(arr = [15,88], pieces = [[88],[15]]))