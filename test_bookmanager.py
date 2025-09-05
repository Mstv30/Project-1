import unittest
from book import Book
from book_manager import BookManager

class TestBookManager(unittest.TestCase):
    def setUp(self):
        self.book_manager = BookManager()

    def test_add_book(self):
        """Test menambahkan buku"""
        book = Book("Pemrograman", "Andi", 2020)
        self.book_manager.add_book(book)
        self.assertEqual(1, self.book_manager.get_book_count())

    def test_remove_existing_book(self):
        """Test menghapus buku yang ada"""
        book = Book("Basis Data", "Erlangga", 2021)
        self.book_manager.add_book(book)

        removed = self.book_manager.remove_book("Basis Data")
        self.assertTrue(removed)
        self.assertEqual(0, self.book_manager.get_book_count())

    def test_remove_non_existing_book(self):
        """Test menghapus buku yang tidak ada"""
        removed = self.book_manager.remove_book("Buku Fiksi")
        self.assertFalse(removed)

    def test_find_books_by_author(self):
        """Test mencari buku berdasarkan penulis"""
        book1 = Book("AI", "Andi", 2022)
        book2 = Book("ML", "Andi", 2023)
        book3 = Book("Jaringan", "Budi", 2021)
        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)
        self.book_manager.add_book(book3)

        results = self.book_manager.find_books_by_author("Andi")
        self.assertEqual(2, len(results))
        self.assertIn(book1, results)
        self.assertIn(book2, results)

    def test_get_all_books(self):
        """Test mendapatkan semua buku"""
        book1 = Book("AI", "Andi", 2022)
        book2 = Book("ML", "Budi", 2021)
        self.book_manager.add_book(book1)
        self.book_manager.add_book(book2)

        all_books = self.book_manager.get_all_books()
        self.assertEqual(2, len(all_books))
        self.assertIn(book1, all_books)
        self.assertIn(book2, all_books)

if __name__ == '__main__':
    unittest.main()
