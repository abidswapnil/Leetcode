class Solution:
    def numberOfSpecialChars(self, word: str) -> int:
      res = 0
      map = defaultdict()

      for i in range(len(word)):
        if word[i].isupper():
          if word[i] in map: continue
        map[word[i]] = i

      for k, v in map.items():
        if k.islower() and k.upper() in map and map[k] < map[k.upper()]:
          res += 1

      return res