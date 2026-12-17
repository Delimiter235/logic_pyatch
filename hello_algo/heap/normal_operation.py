import heapq


min_heap, min_flag = [], 1
max_heap, max_flag = [], -1

heapq.heappush(min_heap, min_flag*1)
heapq.heappush(min_heap, min_flag*2)
heapq.heappush(min_heap, min_flag*3)
heapq.heappush(min_heap, min_flag*4)
heapq.heappush(min_heap, min_flag*5)

heapq.heappush(max_heap, max_flag*1)
heapq.heappush(max_heap, max_flag*2)
heapq.heappush(max_heap, max_flag*3)
heapq.heappush(max_heap, max_flag*4)
heapq.heappush(max_heap, max_flag*5)

peek = max_flag * max_heap[0]

if __name__ == "__main__":
    #print(min_heap)
    #print(max_heap)
    #print(peek)
    #print(len(max_heap))
    lst = []
    for n in range(len(max_heap)):
        val = max_flag * heapq.heappop(max_heap)
        lst.append(val)
    print(lst)
