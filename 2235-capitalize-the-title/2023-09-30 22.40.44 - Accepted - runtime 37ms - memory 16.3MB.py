class Solution:
    def capitalizeTitle(self, title: str) -> str:
      titl = title.split()
      stack = []
      for w in titl:
        if len(w) <= 2:
          stack.append(w.lower())
        else: stack.append(w[0].upper()+w[1:].lower())
      return ' '.join(stack) 