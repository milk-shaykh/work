class q:
    def __init__(self, size, front=None):
        self.__size = size
        self.__front = 0
        self.__rear = -1
        self.__data = [None for _ in range(self.__size)]

    def nQ(self, value):
        if self.__rear == self.__size - 1:
            raise ValueError("Queue is full!")
        else:
            self.__rear += 1
            self.__data[self.__rear] = value

    def dQ(self):
        if self.__front > self.__rear:
            raise ValueError("Queue is empty!")
        else:
            for i in range(len(self.__data - 1)):
                self.__data[i] == self.__data[i+1]
            self.__rear