class Solution:
    def kthDistinct(self, arr: List[str], k: int) -> str:
      m, stack = {}, []
      
      for s in arr:
        m[s] = m.get(s, 0) + 1
        
      for i in arr:
        if m[i] == 1:
          stack.append(i)
      
      return stack[k-1] if len(stack) >= k else ''