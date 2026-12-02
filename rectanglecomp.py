class rectangle:
    def __init__(self,length,width):
        self.__length=length
        self.__width=width
    def area(self):
        return self.__length*self.__width
    def __lt__(self,other):
        return self.area()<other.area()

r1=rectangle(10,5)
r2=rectangle(8,8)

if r1<r2:
    print("Rectangle 1 has smaller area")
else:
    print("Rectangle 2 has smaller area")
