import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("aw_fb_data.csv")
transformed = df.copy()
transformed['calories'] = transformed['calories'].transform(np.log1p)
transformed['calories'].hist()
plt.show()
