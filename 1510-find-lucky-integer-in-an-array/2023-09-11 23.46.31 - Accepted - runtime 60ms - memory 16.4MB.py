class Solution:
  def findLucky(self, arr: list[int]) -> int:
    map = {}
    stack = []
    
    for i in range(len(arr)):
      map[arr[i]] = map.get(arr[i], 0) +1
      
    for n in arr:
      if n == map[n]:
        stack.append(n)
      
    for k,v in map.items():
      if k == v and v == max(stack):
        return k
    return -1
      

s = Solution()
print(s.findLucky(arr = [19,12,11,14,18,8,6,6,13,9,8,3,10,10,1,10,5,12,13,13,9]))