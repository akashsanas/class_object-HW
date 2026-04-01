
#  Create 5 classes with 2 attributes and 1 method

# Class 1

class Bike:
    def __init__(self, bn, bc, bm):   
        self.Bike_name = bn
        self.Bike_company = bc
        self.Bike_model = bm

    def display(self):
        print(self.Bike_name, self.Bike_company, self.Bike_model) 

# create objects 
b1 = Bike("splender", "Honda", 2024)   
b2 = Bike("Activa", "Honda", 2022)
b3 = Bike("Bullet", "Royal Enfield", 2025)   

# call method
b1.display()
print(b1.Bike_name)

# class 2

class Pen:
    def __init__(self,pn,pc,ph):
        self.pen_name = pn
        self.pen_company = pc
        self.pen_height = ph

    def display(self):
        print(self.pen_name,self.pen_company,self.pen_height)

# create objects 
p1 = Pen("Trimak","GM pens","15cm")
p2 = Pen("cells","gripss","20cm")
p3 = Pen("Montex","ether","22cm")

#call method
print(p2.pen_height)
print(p1.pen_name)
print(p3.pen_company)

# Class 3

class milk:
    def __init__(self, mc, mp, md):
        self.milk_company = mc
        self.milk_product = mp
        self.milk_delivery = md

    def display(self): 

        print(self.milk_company, self.milk_product, self.milk_delivery)  


# create objects 
m1 = milk("Amul", "Dahi", "Satara")
m2 = milk("Govind", "Milk shake", "Pune")
m3 = milk("Katraj", "Lassi", "Baramati")

#call methods
print(m1.milk_company)
m1.display()
m2.display()
m3.display()

# Class 4
class cloths:
    def __init__(self,cb,cs,cc):
        self.cloths_brand = cb
        self.cloths_size = cs
        self.cloths_colours = cc
    def display(self):
        print(self.cloths_brand,self.cloths_size,self.cloths_colours)

c1 = cloths("US polo","XXL","Black")
c2 = cloths("Lacoste","XL","White")
c3 = cloths("Rare Rabit","S","Pink")

print(c1.cloths_brand)
print(c2.cloths_colours)
c3.display()

# class 5

class fan:
    def __init__(self, fc, fs):
        self.fan_company = fc
        self.fan_speed = fs

    def display(self):
        print(self.fan_company, self.fan_speed)

class fan:
    def __init__(self, fc, fs):
        self.fan_company = fc
        self.fan_speed = fs

    def display(self):
        print(self.fan_company, self.fan_speed)

# create objects 
f1 = fan("kushal", 40)
f2 = fan("usha", 50)
f3 = fan("vijay", 60)

# call method
f3.display()