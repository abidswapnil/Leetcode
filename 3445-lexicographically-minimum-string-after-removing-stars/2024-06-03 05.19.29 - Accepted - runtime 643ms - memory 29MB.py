class Solution:
    def clearStars(self, s: str) -> str:
      temp, ans = [], []
      
      for i in range(len(s)):
        if s[i] == '*':
          ans.append('0')
          ans[-heapq.heappop(temp)[1]] = '0'
        else:
          ans.append(s[i])
          heapq.heappush(temp, (s[i], -i))
      
      return ''.join([x for x in ans if x.isalpha()])