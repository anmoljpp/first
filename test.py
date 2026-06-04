import pandas as pd

data = pd.read_csv("dataset.csv")

# dropna

# print(data.dropna(axis = 1)
# only work on mobno

# print(data.dropna(subset = ["mobno"], axis=0))

# fillna method: 
# print(data.fillna(0))
# print(data.fillna(method = "ffill"))
# print(data.fillna(method = "bfill"))
# print(data.fillna("clear", limit = 1))
# name column replace with unknown
print(data["name"].fillna("unknown"))

ijsoijsjdfoijfoifjsofjsoisdjfsdoifjsdoisjfojsdfoij
