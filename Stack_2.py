class stack():
    def __init__(self, n):
        self.stack = []
        self.n = n
    def push(self, k):
        #k = int(input("Please enter a number: "))
        for i in range (self.n):
            if len(self.stack) < self.n:
                self.stack.append(k)
                print(self.stack)
            else:
                print("Stack is already full")
    def pop(self):
        if len(self.stack) == 0:
            print("Stack is empty")
        else:
            self.stack.pop(-1)
            print(self.stack)
n = int(input("Please enter a number: "))
s = stack(n)
for i in range(n):
    num = int(input("Give the number you want to push: "))
    s.push(num)     