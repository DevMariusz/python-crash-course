class ReadingList:
    def __init__(self, name) -> None:
        self.owner = name
        self.to_read = []
        self.reading = []
        self.finished = []
    
    def __str__(self) -> str:
        message = f"{self.owner}'s reading list: {len(self.to_read)} to read, {len(self.reading)} reading, {len(self.finished)} finished ({self.total_count} total.)"
        return message
    
    def add_to_read(self,title):
        self.to_read.append(title)
    def start_book(self,title):
        if title in self.to_read:
            self.to_read.remove(title)
            self.reading.append(title)
            print(f"Added {title} to reading list.")
        else:
            print(self.reading)
            save_book = input(f"{title} was not on the to read list, add to reading list? (y/n): ")
            if save_book=="y":
                self.reading.append(title)
    def finish_book(self, title):
        if title in self.to_read:
            self.to_read.remove(title)
            self.finished.append(title)
        elif title in self.reading:
            self.reading.remove(title)
            self.finished.append(title)
        else:
            save_book = input(f"{title} was not on the to read or reading list, add to finished list? (y/n): ")
            if save_book=="y":
                self.finished.append(title)
    def print_status(self):
        print("\nCurrently reading:")
        for num,book in enumerate(self.reading):
            print(f"{num+1}. {book}")
        print("\nRead next:")
        for num,book in enumerate(self.to_read):
            print(f"{num+1}. {book}")
        print("\nFinished reading:")
        for num,book in enumerate(self.finished):
            print(f"{num+1}. {book}")


    @property
    def total_count(self):
        total=len(self.to_read)+len(self.reading)+len(self.finished)
        return total
    










marions_books = ReadingList("Mariusz")
marions_books.add_to_read("Enders Game")
marions_books.start_book("Enders Game")
marions_books.start_book("Mist Born")
marions_books.finish_book("Fallout")
marions_books.finish_book("Enders Game")
print(f"{marions_books.total_count} books.")

marions_books.print_status()

print(marions_books)

#print(marions_books.to_read)

