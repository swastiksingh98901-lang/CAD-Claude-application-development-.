queue = []

queue.append('A')
queue.append('B')
queue.append('C')
print(f"Queue after enqueue operations: {queue}")

popped_element = queue.pop(0)
print(f"Dequeued element: {popped_element}")
print(f"Queue after dequeue operation: {queue}")

if queue:
    front_element = queue[0]
    print(f"Front element (peek): {front_element}")

is_empty = not bool(queue)
print(f"Is queue empty?: {is_empty}")
