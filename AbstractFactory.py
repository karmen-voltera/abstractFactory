import ABC from abc
import MovieType
import Genre

class AbstractFactory(abc):
    @abc.abstractmethod
    def get_movie_type(self, movie_type):
        pass
    
    @abc.abstractmethod
    def get_genre(self):
        pass

class MovieFactory(AbstractFactory):
    def get_movie_type(self, movie_type):
        if movie_type == 'Bollywood':
            return MovieType.Bollywood()
        else:
            return MovieType.Hollywood()

class GenreFactory(AbstractFactory):
    def get_genre(self, genre):
        if genre == 'Action':
            return Genre.Action()
        else:
            return Genre.Comedy()