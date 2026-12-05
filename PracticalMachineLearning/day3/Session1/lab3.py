import numpy as np
 
f1 = open("one.txt", "w")
f1.write("10\n")
f1.write("20\n")
f1.write("30\n")
f1.write("40\n")
f1.close()


f1 = open("two.txt", "w")
f1.write("1\n")
f1.write("2\n")
f1.write("3\n")
f1.write("4\n")
f1.close()

# ************************************************

arr1 = np.loadtxt("one.txt", dtype=int)

print(arr1)


# *************************************************

arr2 = np.loadtxt("two.txt", dtype=int)

print(arr2)


# ***************************************************

res = arr1 + arr2
print(res)