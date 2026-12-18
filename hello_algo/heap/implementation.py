class MyMaxHeap:
    def __init__(self, arr: list[int]):
        self._max_heap = arr

    def size(self):
        return len(self._max_heap)

    def to_array(self) -> list[int]:
        return self._max_heap

    def get(self, idx: int):
        if idx >= self.size():
            raise IndexError("Index out of range")

    def left(self, idx: int) -> int:
        return idx * 2 + 1

    def right(self, idx: int) -> int:
        return idx * 2 + 2

    def parent(self, idx: int) -> int:
        return (idx - 1) // 2

    def peek(self) -> int | None:
        return self._max_heap[0]

    def push(self, val: int):
        self._max_heap.append(val)

        # Heapify
        tgt_idx = self.size() - 1
        self.sift_up(tgt_idx)

    def swap(self, i: int, j: int):
        self._max_heap[i], self._max_heap[j] =\
        self._max_heap[j], self._max_heap[i]

    def sift_up(self, idx: int):
        while True:
            p_idx = self.parent(idx)
            # It is valid that value parent equals to value of child
            if p_idx < 0 or self._max_heap[p_idx] >= self._max_heap[idx]:
                break
            self.swap(idx, p_idx)
            idx = p_idx

    def pop(self) -> int:
        self.swap(0, self.size()-1)
        res = self._max_heap.pop()
        #self.sift_down(0)
        self.sift_down_karhets(0)
        return res

    def get_max_idx(self, idx: int) -> int:
        left_idx = self.left(idx)
        right_idx = self.right(idx)

        # Have no child
        if left_idx >= self.size():
            return idx
        curr_val = self._max_heap[idx]
        left_val = self._max_heap[left_idx]
        # Only have left child
        if right_idx >= self.size():
            if curr_val >= left_val:
                return idx
            else:
                return left_idx
        right_val = self._max_heap[right_idx]
        # All children exist
        max_val = max(curr_val, left_val, right_val)
        if max_val == curr_val: 
            return idx
        elif max_val == left_val:
            return left_idx
        else:
            return right_idx

    def sift_down(self, idx: int):
        while True:
            max_idx = self.get_max_idx(idx)
            if idx == max_idx: break
            self.swap(idx, max_idx)
            idx = max_idx

    def sift_down_karhets(self, idx: int):
        while True:
            max_idx, left_idx, right_idx =\
            idx, self.left(idx), self.right(idx)
            if left_idx < self.size() and\
                self._max_heap[left_idx] > self._max_heap[max_idx]:
                max_idx = left_idx
            if left_idx < self.size() and\
                self._max_heap[left_idx] > self._max_heap[max_idx]:
                max_idx = left_idx
            if max_idx == idx:
                break
            self.swap(idx, max_idx)
            idx = max_idx


if __name__ == "__main__":
    x = []
    x = MyMaxHeap(x)
    x.push(3)
    x.push(8)
    x.push(10)
    #x.push(20)
    #print(x.to_array())
