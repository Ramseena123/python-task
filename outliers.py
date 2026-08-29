
import pandas as pd
df = pd.DataFrame({
    'Salary': [40000, 45000, 50000, 55000, 60000, 65000, 200000]
})

Q1 = df['Salary'].quantile(0.25)
Q3 = df['Salary'].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df['Salary'] < lower_limit) |
    (df['Salary'] > upper_limit)
]

print(outliers)