class Person:
    def __init__(self, name, city, age):
        self.name = name
        self.city = city 
        self.age = age 

    def show(self):
        print(self.name, self.city, self.age)

    def __str__(self):
        return "%s-%s-%s" %(self.name, self.city, self.age)

    def __repr__(self):
        return "%s-%s-%s" %(self.name, self.city, self.age)
    


p1 = Person("Sofia", "Mumbai", 26)
p2 = Person("Moren", "Kolkata", 30)
p3 = Person("Georj", "Goa", 21)
p4 = Person("Kiya", "Jaipur", 26)
p5 = Person("Chilikam pelli kondareddy", "Madurai", 27)


p1.show()
print(p1) # print fn auto calls __str__ ()


arr = [p1,p2,p3,p4,p5]

# print(arr)

arr.sort(key=lambda p: p.age)
print(arr)
