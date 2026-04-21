# ldst_toolkit.py

class DynamicArray:
    def __init__(self, capacity=2):
        self.capacity = capacity
        self.size = 0
        self.arr = [None] * capacity

    def append(self, x):
        if self.size == self.capacity:
            self._resize()
        self.arr[self.size] = x
        self.size += 1
        print(f"Appended {x} | Size: {self.size}, Capacity: {self.capacity}")

    def _resize(self):
        print("Resizing...")
        self.capacity *= 2
        new_arr = [None] * self.capacity
        for i in range(self.size):
            new_arr[i] = self.arr[i]
        self.arr = new_arr

    def pop(self):
        if self.size == 0:
            print("Array empty")
            return None
        val = self.arr[self.size - 1]
        self.size -= 1
        return val

    def display(self):
        print("Array:", self.arr[:self.size])


# -------- Singly Linked List --------
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, x):
        new_node = Node(x)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, x):
        new_node = Node(x)
        if not self.head:
            self.head = new_node
            return
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = new_node

    def delete_by_value(self, x):
        temp = self.head
        if temp and temp.data == x:
            self.head = temp.next
            return
        prev = None
        while temp and temp.data != x:
            prev = temp
            temp = temp.next
        if temp:
            prev.next = temp.next

    def traverse(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")


# -------- Stack using SLL --------
class Stack:
    def __init__(self):
        self.head = None

    def push(self, x):
        node = Node(x)
        node.next = self.head
        self.head = node

    def pop(self):
        if not self.head:
            return None
        val = self.head.data
        self.head = self.head.next
        return val

    def peek(self):
        return self.head.data if self.head else None


# -------- Queue using SLL --------
class Queue:
    def __init__(self):
        self.head = self.tail = None

    def enqueue(self, x):
        node = Node(x)
        if not self.tail:
            self.head = self.tail = node
            return
        self.tail.next = node
        self.tail = node

    def dequeue(self):
        if not self.head:
            return None
        val = self.head.data
        self.head = self.head.next
        return val

    def front(self):
        return self.head.data if self.head else None


# -------- Parentheses Checker --------
def is_balanced(expr):
    stack = Stack()
    pairs = {')': '(', '}': '{', ']': '['}

    for ch in expr:
        if ch in "({[":
            stack.push(ch)
        elif ch in ")}]":
            if stack.pop() != pairs[ch]:
                return False

    return stack.peek() is None


# -------- MAIN --------
if __name__ == "__main__":
    print("---- Dynamic Array ----")
    da = DynamicArray()
    for i in range(10):
        da.append(i)

    print("Pop:", da.pop(), da.pop(), da.pop())
    da.display()

    print("\n---- Linked List ----")
    sll = SinglyLinkedList()
    sll.insert_at_beginning(3)
    sll.insert_at_beginning(2)
    sll.insert_at_end(4)
    sll.insert_at_end(5)
    sll.traverse()
    sll.delete_by_value(4)
    sll.traverse()

    print("\n---- Stack ----")
    st = Stack()
    st.push(10)
    st.push(20)
    print("Peek:", st.peek())
    print("Pop:", st.pop())

    print("\n---- Queue ----")
    q = Queue()
    q.enqueue(1)
    q.enqueue(2)
    print("Front:", q.front())
    print("Dequeue:", q.dequeue())

    print("\n---- Parentheses ----")
    tests = ["([])", "([)]", "(((", ""]
    for t in tests:
        print(t, "->", is_balanced(t))