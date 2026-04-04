from typing import List

class Contract:
    all = []

    def __init__(self, author: 'Author', book: 'Book', date: str, royalties: int):
        self.author = author
        self.book = book
        self.date = date
        self.royalties = royalties
        Contract.all.append(self)

    @property
    def author(self) -> 'Author':
        return self.__author
    
    @author.setter
    def author(self, value: 'Author'):
        if not isinstance(value, Author):
            raise Exception("Must be an Author")
        self.__author = value

    @property
    def book(self) -> 'Book':
        return self.__book
    
    @book.setter
    def book(self, value: 'Book'):
        if not isinstance(value, Book):
            raise Exception("Must be a Book")
        self.__book = value

    @property
    def date(self) -> str:
        return self.__date
    
    @date.setter
    def date(self, value: str):
        if not isinstance(value, str):
            raise Exception("Must be a string")
        self.__date = value

    @property
    def royalties(self) -> int:
        return self.__royalties

    @royalties.setter
    def royalties(self, value: int):
        if not isinstance(value, int):
            raise Exception("Must be an integer")
        self.__royalties = value

    @classmethod
    def contracts_by_date(cls, date: str) -> List['Contract']:
        return [contract for contract in cls.all if contract.date == date]
    
class Author:
    def __init__(self, name: str):
        self.name = name

    def contracts(self) -> List['Contract']:
        return [contract for contract in Contract.all if contract.author == self]
    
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
        return [contract for contract in Contract.all if contract.book == self]
    
    def authors(self) -> List['Author']:
        return [contract.author for contract in self.contracts()]