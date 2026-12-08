import pandas as pd

df = pd.read_csv("student_performance.csv")
print(df.shape)
print(df[["final_score"]].mean())
print(df[["final_score"]].median())
print(df[["final_score"]].mode())