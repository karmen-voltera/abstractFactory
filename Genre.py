import abc

class Genre(abc.ABC):
    def __init__(self, genre):
        self._genre = genre
    
    @property
    def genre(self):
        ...

    

class Action(Genre):
    def __init__(self):
        super().__init__('Action')
    
    @property
    def genre(self):
        print('Action genre is selected')
        return self._genre


class Comedy(Genre):
    def __init__(self):
        super().__init__('Comedy')
        
    @property
    def genre(self):
        print('Comedy genre is selected')
        return self._genre
