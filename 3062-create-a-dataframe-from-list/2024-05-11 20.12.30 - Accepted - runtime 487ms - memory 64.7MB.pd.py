import pandas as pd

def createDataframe(student_data: List[List[int]]) -> pd.DataFrame:
  tabular_data = {"student_id": [], "age": []}
  for i in range(len(student_data)):
    tabular_data["student_id"].append(student_data[i][0])
    tabular_data["age"].append(student_data[i][1])
  
  return pd.DataFrame(tabular_data)
  
