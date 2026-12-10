class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None
class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head = new_node
        self._size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node  # new_node.next_node = None czy coś
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is self.tail:
            if self.head is None:
                return None
            else:
                removed_value = self.head.value
                self.head = None
                self.tail = None
                self._size -= 1
                return removed_value
        else:
            removed_value = self.head.value
            self.head = self.head.next_node
            self._size -= 1
            return removed_value
    def remove_from_end(self):
        if self.tail is self.head:
            if self.tail is None:
                return None
            else :
                removed_value = self.tail.value
                self.tail = None
                self.head = None
                self._size -=1
                return removed_value
        else:
            current_node = self.head
            removed_value = self.tail.value
            while current_node.next_node is not self.tail:
                current_node = current_node.next_node
            current_node.next_node = None
            self.tail = current_node
            self._size -= 1
            return removed_value

    def remove_value(self, value):
        if self.head is self.tail:
            if self.head is None:
                return None
            elif self.head.value == value :
                removed_value = self.head.value
                self.head = None
                self.tail = None
                self._size -= 1
                return removed_value
            elif self.head.value != value:
                return None
        else:
            current = self.head
            if current.value == value:
                removed_value = self.head.value
                self.head = self.head.next_node
                self._size -= 1
                return removed_value
            else:
                while  current.next_node is not None and current.next_node.value != value:
                    current = current.next_node
                if current.next_node is None:
                    return None
                elif current.next_node is self.tail:
                    removed_value = self.tail.value
                    self.tail = current
                    current.next_node = None
                    self._size-=1
                    return removed_value
                else:
                    removed_value = current.next_node.value
                    current.next_node = current.next_node.next_node
                    self._size -= 1
                    return removed_value
    def find(self, value):
        current = self.head
        while current is not None and current.value != value:
            current = current.next_node
        if current is None:
            return None
        else:
            return current
    def to_list(self):
        lista = []
        current = self.head
        while current is not None:
            lista.append(current.value)
            current = current.next_node
        return lista
    def count_elements(self):
        return self._size

class DoublyLinkedList(SinglyLinkedList):
    def __init__(self):
        super().__init__()

    def add_at_beginning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.head = new_node
        self._size += 1
    def add_at_end(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
            self.tail = new_node
        self._size += 1

    def remove_from_beginning(self):
        if self.head is self.tail:
            if self.head is None:
                return None
            else:
                removed_value = self.head.value
                self.head = None
                self.tail = None
                self._size -= 1
                return removed_value
        else:
            removed_value = self.head.value
            self.head = self.head.next_node
            self.head.previous_node = None
            self._size -= 1
            return removed_value
    def remove_from_end(self):
        if self.tail is self.head:
            if self.tail is None:
                return None
            else :
                removed_value = self.tail.value
                self.tail = None
                self.head = None
                self._size -=1
                return removed_value
        else:
            removed_value = self.tail.value
            self.tail = self.tail.previous_node
            self.tail.next_node = None
            self._size -= 1
            return removed_value
    def remove_value(self, value):
        if self.head is self.tail:
            if self.head is None:
                return None
            elif self.head.value == value :
                removed_value = self.head.value
                self.head = None
                self.tail = None
                self._size -= 1
                return removed_value
            elif self.head.value != value:
                return None
        else:
            current = self.head
            if current.value == value:
                removed_value = self.head.value
                self.head = self.head.next_node
                self.head.previous_node = None
                self._size -= 1
                return removed_value
            else:
                while  current is not None and current.value != value:
                    current = current.next_node
                if current is None:
                    return None
                elif current is self.tail:
                    removed_value = self.tail.value
                    self.tail = current.previous_node
                    self.tail.next_node = None
                    self._size-=1
                    return removed_value
                else:
                    removed_value = current.value
                    current.previous_node.next_node = current.next_node
                    current.next_node.previous_node = current.previous_node
                    self._size -= 1
                    return removed_value
    def to_list_reverse(self):
        lista = []
        current = self.tail
        while current is not None:
            lista.append(current.value)
            current = current.previous_node
        return lista
class CircularSinglyLinkedList(SinglyLinkedList):
    def __init__(self):
        super().__init__()
    def add_at_beginning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            new_node.next_node = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.tail.next_node = new_node
            self.head = new_node
        self._size += 1
    def add_at_end(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            new_node.next_node = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            new_node.next_node = self.head
            self.tail = new_node

        self._size += 1
    def remove_from_beginning(self):
        if self.head is self.tail:
            if self.head is None:
                return None
            else:
                removed_value = self.head.value
                self.head = None
                self.tail = None
                self._size -= 1
                return removed_value
        else:
            removed_value = self.head.value
            self.head = self.head.next_node
            self.tail.next_node = self.head
            self._size -= 1
            return removed_value
    def remove_from_end(self):
        if self.tail is self.head:
            if self.tail is None:
                return None
            else :
                removed_value = self.tail.value
                self.tail = None
                self.head = None
                self._size -=1
                return removed_value
        else:
            current_node = self.head
            removed_value = self.tail.value
            while current_node.next_node is not self.tail:
                current_node = current_node.next_node
            current_node.next_node = self.head
            self.tail = current_node
            self._size -= 1
            return removed_value
    def remove_value(self, value):
        if self.head is self.tail:
            if self.head is None:
                return None
            elif self.head.value == value :
                removed_value = self.head.value
                self.head = None
                self.tail = None
                self._size -= 1
                return removed_value
            elif self.head.value != value:
                return None
        else:
            current = self.head
            if current.value == value:
                removed_value = self.head.value
                self.head = self.head.next_node
                self.tail.next_node = self.head
                self._size -= 1
                return removed_value
            else:
                while  current.next_node is not self.head and current.next_node.value != value:
                    current = current.next_node
                if current.next_node is self.head:
                    return None
                elif current.next_node is self.tail:
                    removed_value = self.tail.value
                    self.tail = current
                    current.next_node = self.head
                    self._size-=1
                    return removed_value
                else:
                    removed_value = current.next_node.value
                    current.next_node = current.next_node.next_node
                    self._size -= 1
                    return removed_value
    def find(self, value):
        if self.head is None:
            return None
        current = self.head
        if current.value == value:
            return current
        else:
            current = current.next_node
        while current is not self.head and current.value != value:
            current = current.next_node
        if current is self.head:
            return None
        else:
            return current
    def to_list(self):
        lista = []
        if self.head is None:
            return lista
        current = self.head
        lista.append(current.value)
        current = current.next_node
        while current is not self.head:
            lista.append(current.value)
            current = current.next_node
        return lista
class CircularDoublyLinkedList(DoublyLinkedList):
    def __init__(self):
        super().__init__()
    def add_at_beginning(self,value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
            self.head = new_node
        self._size += 1
    def add_at_end(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
            new_node.next_node = new_node
            new_node.previous_node = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node
            new_node.previous_node = self.tail
            new_node.next_node = self.head
            self.head.previous_node = new_node
            self.tail = new_node

        self._size += 1
    def remove_from_beginning(self):
        if self.head is self.tail:
            if self.head is None:
                return None
            else:
                removed_value = self.head.value
                self.head = None
                self.tail = None
                self._size -= 1
                return removed_value
        else:
            removed_value = self.head.value
            self.head = self.head.next_node
            self.tail.next_node = self.head
            self.head.previous_node = self.tail
            self._size -= 1
            return removed_value
    def remove_from_end(self):
        if self.tail is self.head:
            if self.tail is None:
                return None
            else :
                removed_value = self.tail.value
                self.tail = None
                self.head = None
                self._size -=1
                return removed_value
        else:
            current_node = self.head
            removed_value = self.tail.value
            while current_node.next_node is not self.tail:
                current_node = current_node.next_node
            current_node.next_node = self.head
            self.tail = current_node
            self.head.previous_node = self.tail
            self._size -= 1
            return removed_value
    def remove_value(self, value):
        if self.head is self.tail:
            if self.head is None:
                return None
            elif self.head.value == value :
                removed_value = self.head.value
                self.head = None
                self.tail = None
                self._size -= 1
                return removed_value
            elif self.head.value != value:
                return None
        else:
            current = self.head
            if current.value == value:
                removed_value = self.head.value
                self.head = self.head.next_node
                self.tail.next_node = self.head
                self.head.previous_node = self.tail
                self._size -= 1
                return removed_value
            else:
                while  current.next_node is not self.head and current.next_node.value != value:
                    current = current.next_node
                if current.next_node is self.head:
                    return None
                elif current.next_node is self.tail:
                    removed_value = self.tail.value
                    self.tail = current
                    current.next_node = self.head
                    self.head.previous_node= self.tail
                    self._size-=1
                    return removed_value
                else:
                    removed_value = current.next_node.value
                    current.next_node = current.next_node.next_node
                    current.next_node.previous_node = current
                    self._size -= 1
                    return removed_value
    def find(self, value):
        if self.head is None:
            return None
        current = self.head
        if current.value == value:
            return current
        else:
            current = current.next_node
        while current is not self.head and current.value != value:
            current = current.next_node
        if current is self.head:
            return None
        else:
            return current
    def to_list_reverse(self):
        lista = []
        if self.tail is None:
            return lista
        current = self.tail
        lista.append(current.value)
        current = current.previous_node
        while current is not self.tail:
            lista.append(current.value)
            current = current.previous_node
        return lista
class QueueFIFO:
    def __init__(self):
        self.lista = SinglyLinkedList()
    def enqueue(self,value):
        return self.lista.add_at_end(value)
    def dequeue(self):
        return self.lista.remove_from_beginning()
    def peek(self):
        if self.lista.head is None:
            return None
        return self.lista.head.value
class StackLIFO:
    def __init__(self):
        self.lista = SinglyLinkedList()
    def push(self, value):
        self.lista.add_at_beginning(value)
    def pop(self):
        return self.lista.remove_from_beginning()

