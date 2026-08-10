class stack:
    def __init__(self):
        self.items = []

    def push(self, item):
        self.items.append(item)

    def pop(self):
        if self.isempty():
            print("stack underflow")
            return None
        return self.items.pop()

    def peek(self):
        if self.isempty():
            print("stack is empty")
            return None
        return self.items[-1]

    def isempty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)


if __name__ == "__main__":
    s = stack()
    s.push(10)
    s.push(20)
    s.push(30)
    print("top element:", s.peek())
    print("popped element", s.pop())
    print("stack size", s.size())