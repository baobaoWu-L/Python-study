# 3. 图书馆系统（组合）
# 要求：
# 1. 定义 Book 类：
#    - 属性：书名、作者、ISBN、是否被借出。
#    - 方法：borrow() 借书（修改状态），return_book() 还书。
# 2. 定义 Library 类：
#    - 属性：书籍列表。
#    - 方法：
#      - add_book(book)：添加新书。
#      - search_book(title)：根据书名查找。
#      - list_books()：输出所有书的信息。
# 3. 模拟：创建图书馆对象，添加 5 本书，借出其中 2 本，并展示状态。
# class Book:
#     def __init__(self,book_name,author,isbn,borrowed):
#         self.book_name = book_name
#         self.author = author
#         self.isbn = isbn
#         self.borrowed = borrowed
#     def borrow(self):
#         if self.borrowed:
#             return '已借出'
#         self.borrowed = True
#         return '借书成功'
#     def return_book(self):
#         self.borrowed = False
#         return '还书成功'
#
#     def __str__(self):
#         return f'书名{self.book_name},作者{self.author},编号{self.isbn},借出{self.borrowed}本书'
# class Library(Book):
#     books = []
#     def __init__(self,books):
#         self.books = books
#     def add_book(self,book=0):
#         self.books.append(book)
#         return book
#     def search_book(self,title):
#         for book in self.books:
#             if book.book_name == title:
#                 return book
#         return '未找到'
#     def list_books(self):
#         for Book in self.books:
#             status = "已借出" if Book.borrow else "可借"
#             print(f"{Book.title} - {Book.author} [{status}]")
#     def __str__(self):
#         return f'添加了{self.add_book()}本书,查询书名为{self.book_name}的书'
# lib = Book(2,'pp',000,5)
# lib1 = Library(1)
# print(lib)
# print(lib1)



class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed:
            return "已被借出"
        self.is_borrowed = True
        return "借书成功"

    def return_book(self):
        self.is_borrowed = False
        return "还书成功"

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def search_book(self, title):
        for book in self.books:
            if book.title == title:
                return book
        return None

    def list_books(self):
        for book in self.books:
            status = "已借出" if book.is_borrowed else "可借"
            print(f"{book.title} - {book.author} [{status}]")

# 测试
lib = Library()
b1 = Book("Python入门", "张三", "001")
b2 = Book("算法基础", "李四", "002")
b3 = Book("无人深空", "HELLO GAME", "003")
b4 = Book("英雄联盟", "Riot", "004")
lib.add_book(b1)
lib.add_book(b2)
lib.add_book(b3)
lib.add_book(b4)
b1.borrow()
b1.return_book()
lib.list_books()























