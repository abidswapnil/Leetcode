class Solution:
  def maximumTime(self, time: str) -> str:
    res = time.split(':')
    h, m = list(res[0]), list(res[1])
    
    if h[0] == '?' and h[1] == '?': h[0] = '2'; h[1] = '3'
    if h[0]== '?':h[0] = '1' if int(h[1]) > 3 else '2'
    if h[1] == '?':h[1] = '9' if int(h[0]) < 2 else '3'
    
    
    if m[0] == '?': m[0]= '5'
    if m[1] == '?': m[1]= '9'
    
      
    return ':'.join([''.join(h), ''.join(m)])
    
s = Solution()
print(s.maximumTime(time = "1?:03"))