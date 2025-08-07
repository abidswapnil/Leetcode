class Solution(object):
  def replaceWords(self, dictionary, sentence):
    sarray = sentence.split()
    i, j = 0, 0

    while i <= len(dictionary)-1:
      if dictionary[i] in sarray[j][0:len(dictionary[i])]:
        sarray[j] = dictionary[i]
      if j == len(sarray)-1:
        i += 1
        j = 0
      else:
        j += 1

    return ' '.join(sarray)
