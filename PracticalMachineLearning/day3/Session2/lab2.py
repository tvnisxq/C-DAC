import numpy as np

x = [2020, 2021, 2022, 2023, 2024, 2025]
y = [250, 356, 400, 460, 550, 660]

n = len(x)

#* Calculate X mean and Y mean
x_mean = sum(x) / n
y_mean = sum(y) / n

#* Calculate XY mean
xy = 0
for i in range(n):
    xy = xy + (x[i] * y[i])

xy_mean = xy / n


#* Calculate X square mean
x2 = 0
for i in range(n):
    x2 = x2 + (x[i] ** 2)

x2_mean = x2 / n


#* Calculate X mean square
x_mean_square = x_mean ** 2


#* Calculate Slope
m = (xy_mean - x_mean * y_mean) / (x2_mean - x_mean_square)


#* Calculate intercept
c = y_mean - m * x_mean

#* Predict Sales for 2027
a = 2027
y_pred = m * a + c

print("Slope: ", m)
print("Intercept: ", c)
print("Predicted Sales for 2027: ", y_pred)