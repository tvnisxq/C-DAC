# Given dataset

x = [1, 2, 3, 4, 5]
y = [1.2, 1.5, 1.8, 2.6, 3.5]

# Total number of values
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
x2=0
for i in range(n):
    x2 = x2 + (x[i] ** 2)

x2_mean = x2 / n


#* Calculate square of X mean
x_mean_square = x_mean ** 2


#* Calculate slope (m)
m = (xy_mean - (x_mean * y_mean)) / (x2_mean - x_mean_square)


#* Calculate intercept (c)
c = y_mean - (m * x_mean)

print("X Mean: ", x_mean)
print("Y Mean: ", y_mean)
print("XY Mean: ", xy_mean)
print("X Square Mean: ", x2_mean)
print("X Mean Square: ", x_mean_square)
print()
print("Slope: ", m)
print("Intercept:", c)
print()

#* Take X value from user
a = float(input("Enter X value: "))


#* Predict Y value using Linear Regression
y_pred = m * a + c
print("Predicted Y:", y_pred)