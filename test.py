class Frac:
    def __init__(self, num, denom):
        self.__num = num
        self.__denom = denom
        if self.__denom < 0:
            self.__num *= -1
            self.__denom *= -1
        self.simplify()
        
    def simplify(self):
        x = self.__num
        y = self.__denom
        while x % y != 0:
            x, y = y, x % y
        self.__num //= y
        self.__denom //= y
        
    def __str__(self):
        return f"{self.__num} / {self.__denom}"
        
    def __mul__(self, other):
        if type(other) == Frac:
            num = self.__num * other.__num
            denom = self.__denom * other.__denom
        elif type(other) == int:
            num = self.__num * other
            denom = self.__denom
        else:
            raise ValueError(f"Can't multiply a Frac and a {type(other)}!")
        return Frac(num, denom)
        
    def __truediv__(self, other):
        if type(other) == Frac:
            recip = Frac(other.__denom, other.__num)
            return self * other
        elif type(other) == int:
            return Frac(self.__num, self.__denom * other)
        else:
            raise ValueError(f"Can't divide a Frac and a {type(other)}!")
        
    def __add__(self, other):
        if type(other) == Frac:
            num = self.__num * other.__denom + other.__num * self.__denom
            denom = self.__denom * other.__denom
            return Frac(num, denom)
        elif type(other) == int:
            return self + Frac(other, 1)
        else:
            raise ValueError(f"Can't add a Frac and a {type(other)}!")
        
    def __sub__(self, other):
        if type(other) == Frac:
            return self + Frac(-other.__num, other.__denom)
        elif type(other) == int:
            return self + Frac(-other, 1)
        else:
            raise ValueError(f"Can't subtract a Frac and a {type(other)}!")
            
    def __rmul__(self, other):
        if type(other) == int:
            return self * other
        

x = Frac(4,10) # Creates a new Frac object with numerator 4 and denominator of 10, is automatically simplified to 2/5
print(x) # Uses the __str__ magic method to display a nice version of the fraction.
# print(x.__num) # Causes an error as __num is a private method.
y = Frac(3, 7)
print(x * y)
print(x + y)
print(x - y)
print(x / y)
print(x * 4)
#print(1 + x) # Gives an error: we know how to do Frac + int, but not int + Frac! (Even though same mathematically)
print(2 * x) # Works as have implemented __rmul__, which is called when do int * Frac

