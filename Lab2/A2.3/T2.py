import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("aw_fb_data.csv")
one_per_participant = df.copy()
one_per_participant = one_per_participant.drop_duplicates(subset="X1", keep="first")

print("Original shape:", df.shape)
print("One sample per participant shape:", one_per_participant.shape)
