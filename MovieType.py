import abc

class MovieType(abc.ABC):
    def __init__(self, movie_type):
        self._movie_type = movie_type
    
    @property
    def movie_type(self):
        pass

class Bollywood(MovieType):
    def __init__(self):
        super().__init__('Bollywood')
    
    @property
    def movie_type(self):
        print('Bollywood movie type is selected')
        return self._movie_type

class Hollywood(MovieType):
    def __init__(self):
        super().__init__('Hollywood')
    
    @property
    def movie_type(self):
        print('Hollywood movie type is selected')
        return self._movie_type