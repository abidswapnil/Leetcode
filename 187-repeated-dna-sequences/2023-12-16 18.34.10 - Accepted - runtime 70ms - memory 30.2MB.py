class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
      i, dic, stack = 0, defaultdict(int), []
      
      while i < len(s):
        curr = s[i:i + 10]
        dic[curr] += 1
        i += 1
      
      for dna in dic:
        if dic[dna] > 1:
          stack.append(dna)
          
      return stack