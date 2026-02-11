class LinkedList:
    def __init__(self, head=None):
        self.__head = head
        
    def set_head(self, head):
        self.__head = head
    
    def head(self):
        return self.__head
        
    def append(self, value):
        if self.head() is None: # If list is empty, create new node at head
            self.set_head(LLNode(value))
            return
        current_node = self.head()
        while current_node.next() is not None:
            current_node = current_node.next()
        # current_node is pointing to the last node in the list
        current_node.set_next(LLNode(value))
        
    def remove(self, value):
        # List is empty:
        if self.head() is None:
            return ValueError("List is empty!")
        # Deleting the head node
        if self.head().value() == value:
            self.set_head(self.head().next())
            return
        prev = self.head()
        current = self.head().next()
        while current is not None and current.value() != value:
            prev = current
            current = current.next()
        if current is None:
            return ValueError("Value not in list!")
        prev.set_next(current.next())
        
    def insert(self, value, next_value):
        current = self.head()
        while current is not None:
            if current.value() == value:
                current.set_next(LLNode(next_value, current.next()))
                return
            else:
                current = current.next()
        raise ValueError("Item Not In List!")
            
    def __str__(self):
        current_node = self.head()
        ret = str(current_node.value())
        while current_node.next() is not None:
            current_node = current_node.next()
            ret += " -> " + str(current_node.value())
        return ret

class LLNode:
    def __init__(self, value, next_node=None):
        self.__value = value
        self.__next = next_node #Address of next node
    
    def set_value(self, value):
        self.__value = value
        
    def value(self):
        return self.__value
        
    def set_next(self, next_node):
        self.__next = next_node
        
    def next(self):
        return self.__next
        
myList = LinkedList()
myList.append(10)
myList.append(7)
myList.append(4)
myList.append(1)
print(myList)
myList.insert(1, 6)
print(myList)
myList.insert("hello", 6)