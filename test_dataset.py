import pandas as pd

data = pd.read_csv("dataset/career_skills.csv")

print("CAREER SKILLS DATASET")
print(data.head(10))

print("\nAVAILABLE CAREERS:")
print(data["career"].unique())

print("\nSKILLS PER CAREER:")
print(data.groupby("career")["skill"].count())

print("\nDATASET SHAPE:")
print(data.shape)