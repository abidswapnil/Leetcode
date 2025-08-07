class Solution:
    def validateStackSequences(self, pushed: List[int], popped: List[int]) -> bool:
      pushStack, poppedStack = [], []
      i, j = 0, 0
      
      while i < len(pushed):
        pushStack.append(pushed[i])
        i += 1
        while pushStack and pushStack[-1] == popped[j]:
          poppedStack.append(pushStack.pop())
          j += 1
          if poppedStack == popped:
            return True
          
      return poppedStack == popped