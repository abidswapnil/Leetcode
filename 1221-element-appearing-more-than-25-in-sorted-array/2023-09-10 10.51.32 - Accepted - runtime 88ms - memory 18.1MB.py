class Solution:
  def findSpecialInteger(self, arr: list[int]) -> int:
    l = len(arr)
    map = {}
    
    for num in arr:
      map[num] = map.get(num, 0) + 1
    
    for k, v in map.items():
      if (v/l)*100 > 25:
        return k
  
s = Solution()
print(s.findSpecialInteger(arr = [1,1]))