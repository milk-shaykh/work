from array import Array
from memory import memory
from memory import Memory

class List:
    def __init__(self, min_size = 10):
        self.__min_size = min_size
        self.__data = Array(int, self.__min_size)
        self.__length = 0
        
    def __resize(self, new_size):
        if new_size < self.__min_size:
            new_size = self.__min_size
        if self.__length > new_size:
            raise ValueError("Not enough space for existing data.")
        else:
            temp = Array(int, new_size)
            for i in range(self.__length):
                temp[i] = self.__data[i]
            self.__data = temp
                
    def __str__(self):
        if self.__length == 0:
            return "[]"
        ret = "["
        for i in range(self.__length):
            ret += str(memory[self.__data[i]]) + ","
        return ret[:-1] + "]"
        
    def addresses(self):
        if self.__length == 0:
            return "[]"
        ret = "["
        for i in range(self.__length):
            ret += "*" + str(self.__data[i]) + ","
        return ret[:-1] + "]"
    
    def append(self, value):
        address = memory.push(value)
        self.__data[self.__length] = address
        self.__length += 1
        if self.__length >= 0.75 * self.__data.size():
            self.__resize(2*self.__data.size())
    
    def pop(self):
        if self.__length == 0:
            raise ValueError("List is empty!")
        else:
            temp = memory[self.__data[self.__length - 1]]
            memory.free(self.__data[self.__length - 1])
            self.__data[self.__length - 1] = None
            self.__length -= 1
            if self.__length < 0.25 * self.__data.size() and self.__data.size() >= 2 * self.__min_size:
                self.__resize(self.__data.size() // 2)
            return temp
            