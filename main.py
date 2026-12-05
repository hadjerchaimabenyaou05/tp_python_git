import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

data = {
    "Sample": [1, 2, 3, 4, 5],
    "Value": np.array([10.5, 12.3, 9.8, 14.1, 13.0])
}
df = pd.DataFrame(data)
print(df.describe())

sns.barplot(x="Sample", y="Value", data=df)
plt.show() 
print("hello from branch")
