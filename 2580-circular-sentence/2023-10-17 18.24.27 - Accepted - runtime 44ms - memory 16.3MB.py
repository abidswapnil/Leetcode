class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
      s = sentence.split()
      stack = []
      
      for w in s:
        if stack and w[0] == stack[-1]:
          stack.pop()
        else:
          stack.append(w[0])
        stack.append(w[-1])
        
      return len(set(stack)) ==1 