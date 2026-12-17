from collections import deque

customers = ["C1", "C2", "C3", "C4", "C5", "C6"]
actions = ["type A", "type B", "bold", "type C", "delete"]
orders = ["coffee", "tea", "coffee", "bread", "coffee", "tea"]
log = ["U3", "U1", "U3", "U2", "U1", "U4"]

# 1. Queue (FIFO)
queue = deque(customers)
served = [queue.popleft() for _ in range(3)]
print("Queue - Served:", served)
print("Queue - Waiting:", list(queue))

# 2. Stack (LIFO)
stack = list(actions)
for _ in range(3):
    stack.pop()
print("Stack - Remaining:", stack)

# 3. Dictionary (order counts)
order_counts = {}
for item in orders:
    order_counts[item] = order_counts.get(item, 0) + 1
print("Dictionary - Order counts:", order_counts)

# 4. Set (unique visitors, sorted)
unique_visitors = sorted(set(log))
print("Set - Unique visitor count:", len(unique_visitors))
print("Set - Unique visitors (sorted):", unique_visitors)
