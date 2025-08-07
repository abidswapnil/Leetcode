class Solution:
    def simplifyPath(self, path: str) -> str:
      stack = []
      i = 0
      while i < len(path):
        dir = ''
        while i < len(path) and path[i] != '/':
          dir += path[i]
          i += 1

        if dir and dir != '..' and dir != '.':
          stack.append(dir)
        if dir == '..' and stack:
          stack.pop()
        i += 1
      
      if not stack: return '/'
      ans = ''
      for dir in stack:
        ans += '/' + dir
        
      return ans
        
      return ans