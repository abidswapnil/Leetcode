class Solution:
    def minimumLength(self, s: str) -> int:
      q = deque([s[0]])
      
      for i in range(1, len(s)):
        if q[-1][-1] != s[i]: q += [s[i]]
        else: q[-1] += s[i]
      
      while len(q) >= 2 and q[0][0] == q[-1][0]:
        if q: q.popleft()
        if q: q.pop()
      if len(q) == 1 and len(q[-1]) > 1: return 0
      return len(''.join(q))
        