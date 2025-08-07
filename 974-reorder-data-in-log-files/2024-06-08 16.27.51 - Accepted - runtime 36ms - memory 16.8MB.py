class Solution:
    def reorderLogFiles(self, logs: List[str]) -> List[str]:
      let_logs, dig_logs = [], []

      for log in logs:
        if log.split()[1][0].isalpha(): let_logs.append(log)
        else: dig_logs.append(log)

      let_logs.sort(key=lambda x:x.split()[0])
      let_logs.sort(key=lambda x:x.split()[1:])

      return let_logs + dig_logs