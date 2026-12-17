class MyList:
    """ List class """

    def __init__(self):
        self._capacity: int = 10  # capacity
        self._arr: list[int] = [0] * self._capacity
        self._size: int = 0  # valid list length
        self._extend_ratio: int = 2  # ratio of list expendation

    def size(self) -> int:
        """ Access length """
        return self._size

    def capacity(self) -> int:
        return self._capacity

    def get(self, idx: int) -> int:
        """ Access element """
        if idx < 0 or idx >= self._size:
            raise IndexError("Index out of range")
        return self._arr[idx]

    def set(self, num: int, idx: int):
        """ Update element """
        if idx < 0 or idx >= self._size:
            raise IndexError("Index out of range")
        self._arr[idx] = num

    def extend_capacity(self):
        # Build new array and paste original elements to the new one
        extend_part = [0] * self._capacity * (self._extend_ratio - 1)
        self._arr = self._arr + extend_part
        # Update capacity
        self._capacity = self._capacity * self._extend_ratio

    def add(self, num: int):
        if self._size == self._capacity:
            self.extend_capacity()
        self._arr[self._size] = num
        self._size += 1

    def insert(self, num: int, idx: int):
        if idx < 0 or idx >= self._size:
            raise IndexError("Index out of range")
        if self._size == self._capacity:
            self.extend_capacity()
        for i in range(self._size, idx, -1):
            self._arr[i] = self._arr[i-1]
        self._arr[idx] = num
        self._size += 1

    def remove(self, idx: int):
        if idx < 0 or idx >= self._size:
            raise IndexError("Index out of range")
        num = self._arr[idx]
        # The last element cannot be replace with 
        for i in range(idx, self._size-1):
            self._arr[i] = self._arr[i+1]
        self._size -= 1
        return num

    def to_array(self) -> list[int]:
        return self._arr[:self._size]


if __name__ == "__main__":
    x = MyList()
    for i in range(10):
        x.add(i)
