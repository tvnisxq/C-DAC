s = "ravi kumar"


# f1(s) -> ravi
f1 = lambda x: x.split()[0]
print(f1(s))

# f2("s") -> rk
f2 = lambda x: x.split()[0][0] + x.split()[1][0]
print(f2(s))

# f3(5) -> 25
f3 = lambda x: x**2
print(f3(5))

# f4("arun-blr-10-20-30") -> 60
f4 = lambda x: sum( int(i) for i in x.split("-")[2:] )
print(f4("arun-blr-10-20-30"))
