class Solution:
  def interpret(self, command: str) -> str:
    final = ''
    for i in range(len(command)):
      if command[i] == "G":
        final += 'G'
      elif command[i] == "(" and command[i+1] == ")":
        final += 'o'
      elif command[i] == "(" and command[i+1] == "a": final += 'al'
    
    return final
      
    
s = Solution()
print(s.interpret(command = "G()(al)()"))