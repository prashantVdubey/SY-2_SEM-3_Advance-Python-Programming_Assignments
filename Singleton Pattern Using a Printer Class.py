class Printer:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(Printer, cls).__new__(cls)
        return cls._instance

    def print_document(self, document, user):
        print(f"{user} is printing: {document}")


# Multiple users access the same Printer object
printer1 = Printer()
printer2 = Printer()
printer3 = Printer()

printer1.print_document("Assignment.pdf", "User 1")
printer2.print_document("Report.docx", "User 2")
printer3.print_document("Notes.txt", "User 3")

# Verify that only one object exists
print("\nVerifying Singleton:")
print("printer1 is printer2:", printer1 is printer2)
print("printer2 is printer3:", printer2 is printer3)
print("Object IDs:")
print(id(printer1))
print(id(printer2))
print(id(printer3))