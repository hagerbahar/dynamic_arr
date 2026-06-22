class ArrayList:
    def __init__(self, initial_capacity=10):
        """
        Initialize the ArrayList with an initial capacity.
        
        NOTE: In Python, instance variables and methods share the same namespace.
        To avoid 'shadowing' the size() method, use self._size for the counter.
        """
        self._size = 0  # Internal counter (The 'actual' size)
        self._arr = [None] * initial_capacity
        self._capacity = initial_capacity

    def add(self, element):
        """
        Add an element to the end of the ArrayList.
        """
        if self._size == self._capacity:
            self._resize()
        self._arr[self._size] = element
        self._size += 1

    
    def insert(self, index, element):
        """
        Insert an element at the specified index.
        """
        if index < 0 or index > self._size:
            raise IndexError()
        if self._size == self._capacity:
            self._resize()
        
        if index == self._size:
            self.add(element)
            return
        else:
            for i in range(self._size, index, -1):
                self._arr[i] = self._arr[i-1]
            
            self._arr[index] = element
            self._size += 1



    def get(self, index):
        """
        Retrieve the element at the specified index.
        """
        return self._arr[index]


    def remove(self, index):
        """
        Remove the element at the specified index.
        """
        if index < 0 or index > self._size:
            raise IndexError()

        for i in range(index, self._size - 1):
            self._arr[i] = self._arr[i + 1]
        
        self._arr[self._size - 1] = None
        self._size -= 1

     

    def size(self):
        """
        Return the current number of elements in the ArrayList.
        """
        return self._size
        

    def is_empty(self):
        """
        Check if the ArrayList is empty.
        """
        if not self._size:
            return True
        else:
            return False

    def _resize(self):
        """
        Resize the internal array when capacity is reached.
        """
        CAPACITY_MULTIPLIER = 2
        new_capacity = (self._capacity * CAPACITY_MULTIPLIER) if self._capacity else 1
        new_arr = [None] * new_capacity
            
        for i in range(self._size):
            new_arr[i] = self._arr[i]

        self._capacity = new_capacity
        self._arr = new_arr
    
    def display(self):
        for i in range(self._size):
            print(self._arr[i], end=" ")


arr1 = ArrayList(10)

for i in range(16):
    arr1.add(i)

arr1.display()

arr1.remove(0)
arr1.display()



# print(help(list)) 