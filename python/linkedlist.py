
class SinglyLinkedListNode:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None    #Not for all

    def insert_at_tail(self, data):     # 3, 4, (insert 2)
        node = SinglyLinkedListNode(data)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node

    def insert_at_tail_without_tail_pointer(self, data):    # 3, 4, (insert 2)
        node = SinglyLinkedListNode(data)
        if head is None:
            head = node
        else:
            temp = head
            while temp.next is not None:
                temp = temp.next
            temp.next = node
        return head

    def insert_at_head(self, data):
        node = SinglyLinkedListNode(data)
        if head is None:
            head = node
        else:
            node.next = head
            head = node

    def insert_at_pos(self, data, pos):
        node = SinglyLinkedListNode(data)
        current = 1
        temp = self.head
        while current < pos:
            current += 1
            temp = temp.next

        node.next = temp.next
        temp.next = node

    def delete_node(self, pos):
        if pos == 0:
            self.head = self.head.next
        else:
            current = 1
            temp = self.head
            while current < pos:
                current += 1
                temp = temp.next
            temp.next = temp.next.next

    def reverse_list(self):
        prev = None
        temp = self.head
        while temp is not None:
            next_val = temp.next
            temp.next = prev
            prev = temp
            temp = next_val
        
        
    

    def print_values(self):         # 3 4 2
        current_node = self.head
        while current_node is not None:
            print(current_node.data, end=" ")
            current_node = current_node.next

    def print_reverse(self):
        values = []
        temp = self.head
        while temp is not None:
            values.append(temp.data)
            temp = temp.next

        for each in values[::-1]:
            print(each, end=" ")
