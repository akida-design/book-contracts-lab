from typing import List
from datetime import datetime

class Author:
    def __init__(self, name: str):
        self.name = name

    def contracts(self) -> List['Contract']:
        return [contract for contract in Contract._contracts if contract.author == self]
    
    def books(self) -> List['Book']:
        return [contract.book for contract in self.contracts()]
    
    def sign_contract(self, book: 'Book', date: str, royalties: int) -> 'Contract':
        return Contract(self, book, date, royalties)
    
    def total_royalties(self) -> int:
        return sum(contract.royalties for contract in self.contracts())


class Book:
    def __init__(self, title: str):
        self.title = title

    def contracts(self) -> List['Contract']:
        return [contract for contract in Contract._contracts if contract.book == self]
    
    def authors(self) -> List['Author']:
        return [contract.author for contract in self.contracts()]


class Contract:
    _contracts = []

    def __init__(self, author: Author, book: Book, date: str, royalties: int):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract._contracts.append(self)

    @property
    def author(self) -> 'Author':
        return self._author
    
    @author.setter
    def author(self, value: 'Author'):
        if not isinstance(value, Author):
            raise TypeError("Author must be an instance of Author")
        self._author = value

    @property
    def book(self) -> 'Book':
        return self._book
    
    @book.setter
    def book(self, value: 'Book'):
        if not isinstance(value, Book):
            raise TypeError("Book must be an instance of Book")
        self._book = value

    @property
    def date(self) -> str:
        return self._date
    
    @date.setter
    def date(self, value: str):
        if not isinstance(value, str):
            raise TypeError("Date must be a string")
        self._date = value

    @property
    def royalties(self) -> int:
        return self._royalties
    
    @royalties.setter
    def royalties(self, value: int):
        if not isinstance(value, int):
            raise TypeError("Royalties must be an integer")
        self._royalties = value

    @classmethod
    def contracts_by_date(cls, date: str) -> List['Contract']:
        return [contract for contract in cls._contracts if contract.date == date]