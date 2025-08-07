class Solution:
  def minOperations(self, logs: list[str]) -> int:
    stack = []
    for op in logs:
        if stack and op == "../":
          stack.pop()
        elif stack and op == "./":
          continue
        elif op != "../" and op != "./": stack.append(op)
      
    return len(stack)


s = Solution()
print(s.minOperations(logs = ["d1/","../","../","../"]))