class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
      c_count, l_count, u_count, d_count, s_count, prev = 0, 0, 0, 0, 0, None
      
      for a in password:
        if prev and prev == a:
          return False
        else:
          if a.isupper(): u_count +=1
          if a.islower(): l_count +=1
          if a.isdigit(): d_count +=1
          if not a.isalnum(): s_count +=1
        prev = a
      
      return len(password) >= 8 and l_count >= 1 and u_count >= 1 and d_count >= 1 and s_count >= 1