class Solution:
  def slowestKey(self, releaseTimes: list[int], keysPressed: str) -> str:
    pressedDurations = [releaseTimes[i] - releaseTimes[i-1] if i > 0 else releaseTimes[i] - 0 for i in range(len(releaseTimes))]
    map = {}
    stack = []
    
    for i,j in zip(keysPressed, pressedDurations):
      map[i] = max(map.get(i,0), j)
    
    maxi = max(map.values())
    
    for key, val in map.items():
      if val == maxi:
        stack.append(key)
        
    stack.sort()
    return stack[-1]


s = Solution()
print(s.slowestKey(releaseTimes = [19,22,28,29,66,81,93,97], keysPressed = "fnfaaxha"))
#[9, 20, 20, 1]