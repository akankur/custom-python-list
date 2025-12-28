import ctypes

class MeraList:

    def __init__(self):
        self.size = 1
        self.n = 0
        self.A = self.__make__array(self.size)
    #length
    def __len__(self):
        return self.n
    #print
    def __str__(self):
        result = ''
        for i in range(self.n):
            result += str(self.A[i]) + ','
        return '[' + result[:-1] + ']'
    #find
    def __getitem__(self, index):
        if 0 <= index < self.n:
            return self.A[index]
        else:
            return 'IndexError - Index out of range'
    #delete item
    def __delitem__(self, pos):
        if 0 <= pos < self.n:
            for i in range(pos, self.n - 1):
                self.A[i] = self.A[i + 1]
            self.n -= 1
    #append item
    def append(self, item):
        if self.n == self.size:
            self.__resize(self.size * 2)

        self.A[self.n] = item
        self.n += 1
    #pop item
    def pop(self):
        if self.n == 0:
            return 'Empty list'
        value = self.A[self.n - 1]
        self.n -= 1
        return value
    #clear 
    def clear(self):
        self.n = 0
        self.size = 1
        self.A = self.__make__array(self.size)
    #find
    def find(self, item):
        for i in range(self.n):
            if self.A[i] == item:
                return i
        return 'ValueError - not in list'
    #insert
    def insert(self, pos, item):
        if self.n == self.size:
            self.__resize(self.size * 2)

        for i in range(self.n, pos, -1):
            self.A[i] = self.A[i - 1]

        self.A[pos] = item
        self.n += 1
    #remove
    def remove(self, item):
        pos = self.find(item)
        if isinstance(pos, int):
            self.__delitem__(pos)
        else:
            return pos
    #extend
    def extend(self, iterable):
        for item in iterable:
            self.append(item)
    #sum
    def sum(self):
        total = 0
        for i in range(self.n):
            if isinstance(self.A[i], (int, float)):
                total += self.A[i]
            else:
                return "TypeError - non numeric value found"
        return total
    #min
    def min(self):
        if self.n == 0:
            return "ValueError - empty list"

        minimum = self.A[0]
        for i in range(1, self.n):
            if self.A[i] < minimum:
                minimum = self.A[i]
        return minimum
    #sort
    def sort(self):
        for i in range(self.n - 1):
            for j in range(self.n - 1 - i):
                if self.A[j] > self.A[j + 1]:
                    self.A[j], self.A[j + 1] = self.A[j + 1], self.A[j]
    #resize
    def __resize(self, new_capacity):
        B = self.__make__array(new_capacity)
        for i in range(self.n):
            B[i] = self.A[i]
        self.A = B
        self.size = new_capacity
    #make a array
    def __make__array(self, capacity):
        return (capacity * ctypes.py_object)()
l = MeraList()
l.append(5)
l.append(2)
l.append(9)
l.append(1)

print(l)          # [5,2,9,1]
l.sort()
print(l)          # [1,2,5,9]

l.extend([10, 3])
print(l)          # [1,2,5,9,10,3]

print(l.sum())    # 30
print(l.min())    # 1
