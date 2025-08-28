class Book:
    #Assignment 1: Design Your Own Class! 🏗️
    
    def __init__(self, title, author, pages, genre):
        self.title = title
        self.author = author
        self.pages = pages
        self.genre = genre
        self.is_borrowed = False
        self.current_page = 1
    
    def borrow(self):
        if self.is_borrowed:
            return f"'{self.title}' is already borrowed by someone else."
        else:
            self.is_borrowed = True
            return f"You've borrowed '{self.title}'."
    
    def return_book(self):
        if not self.is_borrowed:
            return f"'{self.title}' wasn't borrowed."
        else:
            self.is_borrowed = False
            return f"You've returned '{self.title}'."
    
    def read(self, pages_to_read):
        if not self.is_borrowed:
            return f"You need to borrow '{self.title}' before reading it."
        
        if self.current_page + pages_to_read > self.pages:
            pages_read = self.pages - self.current_page
            self.current_page = self.pages
            return f"You read {pages_read} pages and finished the book!"
        else:
            self.current_page += pages_to_read
            return f"You read {pages_to_read} pages. Now on page {self.current_page}/{self.pages}."
    
    def get_info(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"'{self.title}' by {self.author} ({self.genre}, {self.pages} pages) - {status}"


class Ebook(Book):
    def __init__(self, title, author, pages, genre, file_size):
        super().__init__(title, author, pages, genre)
        self.file_size = file_size  # in MB
        self.bookmark = 1
    
    def download(self):
        return f"Downloading '{self.title}' ({self.file_size}MB)... Done!"
    
    def add_bookmark(self, page):
        if page > self.pages:
            return f"Page {page} doesn't exist. This book only has {self.pages} pages."
        
        self.bookmark = page
        return f"Bookmark added to page {page}."
    
    def jump_to_bookmark(self):
        self.current_page = self.bookmark
        return f"Jumped to bookmark on page {self.bookmark}."
    
    def read(self, pages_to_read):
        # Ebooks have a different reading experience
        if self.current_page + pages_to_read > self.pages:
            pages_read = self.pages - self.current_page
            self.current_page = self.pages
            return f"Scrolled through {pages_read} pages and finished the ebook!"
        else:
            self.current_page += pages_to_read
            return f"Scrolled through {pages_to_read} pages. Now on page {self.current_page}/{self.pages}."
    
    def get_info(self):
        info = super().get_info()
        return info + f" - File Size: {self.file_size}MB"


# Demonstration
if __name__ == "__main__":
    print("=== Regular Book ===")
    my_book = Book("The Great Gatsby", "F. Scott Fitzgerald", 180, "Classic")
    print(my_book.get_info())
    print(my_book.borrow())
    print(my_book.read(25))
    print(my_book.read(30))
    print(my_book.return_book())
    
    print("\n=== Ebook ===")
    my_ebook = Ebook("The Alchemist", "Paulo Coelho", 200, "Fiction", 5)
    print(my_ebook.get_info())
    print(my_ebook.download())
    print(my_ebook.add_bookmark(50))
    print(my_ebook.read(15))
    print(my_ebook.jump_to_bookmark())
    print(my_ebook.read(10))



    
    
    #Activity 2: Polymorphism Challenge! 🎭

    class Animal:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        pass
    
    def speak(self):
        pass


class Dog(Animal):
    def move(self):
        return f"{self.name} is running 🐕"
    
    def speak(self):
        return "Woof! Woof!"


class Bird(Animal):
    def move(self):
        return f"{self.name} is flying 🐦"
    
    def speak(self):
        return "Chirp! Chirp!"


class Fish(Animal):
    def move(self):
        return f"{self.name} is swimming 🐟"
    
    def speak(self):
        return "Blub blub..."


class Snake(Animal):
    def move(self):
        return f"{self.name} is slithering 🐍"
    
    def speak(self):
        return "Hiss..."


class Vehicle:
    def __init__(self, name):
        self.name = name
    
    def move(self):
        pass
    
    def sound(self):
        pass


class Car(Vehicle):
    def move(self):
        return f"{self.name} is driving 🚗"
    
    def sound(self):
        return "Vroom vroom!"


class Plane(Vehicle):
    def move(self):
        return f"{self.name} is flying ✈️"
    
    def sound(self):
        return "Whoosh!"


class Boat(Vehicle):
    def move(self):
        return f"{self.name} is sailing ⛵"
    
    def sound(self):
        return "Horn sound: Toot toot!"


class Bicycle(Vehicle):
    def move(self):
        return f"{self.name} is pedaling 🚴"
    
    def sound(self):
        return "Ring ring!"


# Demonstration
if __name__ == "__main__":
    print("=== Animals Moving ===")
    animals = [
        Dog("Buddy"),
        Bird("Tweety"),
        Fish("Nemo"),
        Snake("Slither")
    ]
    
    for animal in animals:
        print(animal.move())
        print(animal.speak())
        print()
    
    print("=== Vehicles Moving ===")
    vehicles = [
        Car("Toyota"),
        Plane("Boeing 747"),
        Boat("Sailboat"),
        Bicycle("Mountain Bike")
    ]
    
    for vehicle in vehicles:
        print(vehicle.move())
        print(vehicle.sound())
        print()
    
    print("=== All Moving Together ===")
    # Demonstrating polymorphism - all objects have a move() method
    all_movers = animals + vehicles
    
    for mover in all_movers:
        print(mover.move())