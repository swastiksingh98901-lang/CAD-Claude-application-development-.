class Stack:
    def __init__(self):
        self.stack = []

    def push(self, element):
        """Add an element to the top of the stack."""
        self.stack.append(element)

    def pop(self):
        """Remove and return the top element from the stack."""
        if self.is_empty():
            return "Stack is empty"
        return self.stack.pop()

    def peek(self):
        """Return the top element without removing it."""
        if self.is_empty():
            return "Stack is empty"
        return self.stack[-1]

    def is_empty(self):
        """Check if the stack is empty."""
        return len(self.stack) == 0

    def size(self):
        """Return the current size of the stack."""
        return len(self.stack)

my_stack = Stack()
my_stack.push(10)
my_stack.push(20)
my_stack.push(30)
print(f"Stack size: {my_stack.size()}")
print(f"Top element is: {my_stack.peek()}")
print(f"Popped element: {my_stack.pop()}")
print(f"Is stack empty? {my_stack.is_empty()}")
