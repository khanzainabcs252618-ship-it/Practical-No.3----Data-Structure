class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None

    # Insert at End
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            temp = self.head
            while temp.next:
                temp = temp.next
            temp.next = new_node

    # Delete Node
    def delete(self, data):
        temp = self.head

        if temp is None:
            return False

        if temp.data == data:
            self.head = temp.next
            return True

        prev = None

        while temp and temp.data != data:
            prev = temp
            temp = temp.next

        if temp is None:
            return False

        prev.next = temp.next
        return True

    # Traverse List
    def traverse(self):
        temp = self.head

        if temp is None:
            return "List is Empty"

        while temp:
            print(temp.data, end=" -> " if temp.next else "")
            temp = temp.next
        print()

    # Return list as string (used by GUI)
    def display(self):
        temp = self.head
        result = []

        while temp:
            result.append(str(temp.data))
            temp = temp.next

        return " -> ".join(result) if result else "List is Empty"


# ----------------------------
# Console Program
# ----------------------------
if __name__ == "__main__":

    sll = SinglyLinkedList()

    while True:
        print("\n------ Singly Linked List ------")
        print("1. Insert")
        print("2. Delete")
        print("3. Traverse")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            value = input("Enter value to insert: ")
            sll.insert(value)
            print("Node Inserted Successfully.")

        elif choice == "2":
            value = input("Enter value to delete: ")
            if sll.delete(value):
                print("Node Deleted Successfully.")
            else:
                print("Node Not Found.")

        elif choice == "3":
            print("Linked List:")
            sll.traverse()

        elif choice == "4":
            print("Program Ended.")
            break

        else:
            print("Invalid Choice.")
