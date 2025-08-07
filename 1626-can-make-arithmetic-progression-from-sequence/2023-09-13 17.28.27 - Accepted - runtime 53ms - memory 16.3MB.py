class Solution:
  def canMakeArithmeticProgression(self, arr: list[int]) -> bool:
    arr.sort()
    i = 0
    stack = []
    
    if len(arr) ==2:
      return len(set(arr)) == len(arr)
    
    while i < len(arr)-1:
      diff = arr[i+1] - arr[i]
      if stack and diff not in stack:
        return False
      else: stack.append(diff)
      i+=1
    return True

s = Solution()
print(s.canMakeArithmeticProgression([13,12,-12,9,9,16,7,-10,-20,0,18,-1,-20,-10,-8,15,15,16,2,15]))