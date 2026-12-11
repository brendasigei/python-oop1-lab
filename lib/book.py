#!/usr/bin/env python3

class Book:
    def __init__(self,title,page_count):
        self.title = title
        self.page_count =page_count

        @property
        def page_count(self):
            return self._page_count

        @page_count.setter
        def page_count(self, value):
           #only allow integers to be set for page_count
           if isinstance(value, int) :
               self._page_count = value
           else:
               print("page_count must be an integer")

               def turn_page(self):
                   #allows the user to turn to the next page of the book
                   print("flippping the page...wow, you read fast!")        