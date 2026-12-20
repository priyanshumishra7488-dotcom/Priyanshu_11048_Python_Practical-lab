# Name: Priyanshu Mishra | ERP: 11048 | Unit: 4 | Question: 4.3
import numpy as np

np.random.seed(10)
data = np.random.randint(10, 100, 120).astype(float)
matrix = data.reshape(30, 4)
weekly = matrix[:30].reshape(3, 10, 4)

print("Matrix shape:", matrix.shape)
print("Weekly view shape:", weekly.shape)
print("\nFirst 5 days:\n", matrix[:5])
print("\nRow sums (daily totals):", matrix.sum(axis=1))
print("Column means (store averages):", matrix.mean(axis=0))
print("Column standard deviation:", matrix.std(axis=0))
print("Highest store total index:", np.argmax(matrix.sum(axis=0)))

print("\nWeek 1:\n", weekly[0])
print("Store 2 values:", matrix[:, 1])

limit = np.percentile(matrix, 90)
outliers = matrix[matrix > limit]
print("90th percentile:", limit)
print("Outliers:", outliers)

# Broadcasting: convert each store value to percentage of that day's total
daily_totals = matrix.sum(axis=1, keepdims=True)
shares = matrix / daily_totals * 100
print("Percentage share of first 3 days:\n", shares[:3])

# Replace one invalid value using the median of its column
matrix[0, 0] = np.nan
medians = np.nanmedian(matrix, axis=0)
rows, cols = np.where(np.isnan(matrix))
matrix[rows, cols] = medians[cols]
print("Invalid values replaced. First row:", matrix[0])
