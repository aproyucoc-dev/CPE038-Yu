class Book:
    def __init__(self, title, copies):
        self.title = title
        self.copies = copies

    def borrow(self):
        if self.copies > 0:
            self.copies = self.copies - 1
            return True
        else:
            return False
