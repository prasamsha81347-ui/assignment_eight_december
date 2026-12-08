import pandas as pd
df = pd.read_csv("student_performance.csv")
print(df.shape)
print(df[["final_score"]].head())