if __name__ == "__main__":
    stack: list[int] = []
    stack.append(1)
    stack.append(2)
    stack.append(3)
    peek = stack[-1]  # 3
    pop = stack.pop()  # 3
    size = len(stack)  # 2
    is_empty = len(stack) == 0
