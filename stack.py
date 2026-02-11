class stack():
    def __init__(self):
        self.__values = []

    def push(self, value):
        self.__values.append(value)

    def pop(self):
        if self.__values is None:
            raise ValueError("No Items In Stack!")
        ret = self.__values[-1]
        del self.__values[-1]
        return ret
    
mystack = stack()
mystack.push(2)
mystack.push(3)