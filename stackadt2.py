class Stack:
	def __init__(self):
		self.items = []

	def push(self, item):
		self.items.append(item)
		print(item, "inserted into the stack.")

	def pop(self):
		if self.isEmpty():
			print("Stack Underflow!")
		else:
			print("Deleted Element:", self.items.pop())

	def peek(self):
		if self.isEmpty():
			print("Stack is Empty!")
		else:
			print("Top Element:", self.items[-1])

	def display(self):
		if self.isEmpty():
			print("Stack is Empty!")
		else:
			print("Stack Elements (Top to Bottom):")
			for i in range(len(self.items)-1, -1, -1):
				print(self.items[i])

	def size(self):
		print("Stack Size:", len(self.items))

	def isEmpty(self):
		return len(self.items) == 0


if __name__ == "__main__":
	stack = Stack()

	while True:
		print("\n******** STACK OPERATIONS ********")
		print("1. Push")
		print("2. Pop")
		print("3. Peek")
		print("4. Display")
		print("5. Size")
		print("6. Exit")

		try:
			choice = int(input("Enter your choice: "))
		except Exception:
			print("Invalid input. Please enter a number.")
			continue

		if choice == 1:
			try:
				value = int(input("Enter the element to push: "))
			except Exception:
				print("Invalid input. Please enter an integer.")
				continue

			stack.push(value)

		elif choice == 2:
			stack.pop()

		elif choice == 3:
			stack.peek()

		elif choice == 4:
			stack.display()

		elif choice == 5:
			stack.size()

		elif choice == 6:
			print("Exiting Program...")
			break

		else:
			print("Invalid Choice! Please enter a valid option.")