
import pandas as pd
import matplotlib.pyplot as plt

# Sample dataset creation
data = {
    'week': [1, 2, 3, 4, 5],
    'cases': [12, 18, 25, 22, 30]
}
df = pd.DataFrame(data)

# Basic summary
print("Summary Statistics:")
print(df.describe())

# Plotting (user can run this locally)
plt.plot(df['week'], df['cases'])
plt.xlabel('Week')
plt.ylabel('Reported Cases')
plt.title('Sample Epidemic Trend')
plt.show()
