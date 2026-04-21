import FactoryProducer
import AbstractFactory

if __name__ == "__main__":
    #get movie type factory
    movie_factory = FactoryProducer.get_factory('MovieType')
    
    #get an object of Bollywood movie type and call its watch method.
    movie_type1 = movie_factory.get_movie_type('Bollywood')
    print("Movie Type: " + movie_type1.movie_type())
    
    #get an object of Hollywood movie type and call its watch method.
    movie_type2 = movie_factory.get_movie_type('Hollywood')
    print("Movie Type: " + movie_type2.movie_type())
    
    #get genre factory
    genre_factory = FactoryProducer.get_factory('Genre')
    
    #get an object of Action genre and call its watch method.
    genre1 = genre_factory.get_genre('Action')
    print("Genre: " + genre1.genre())
    
    #get an object of Comedy genre and call its watch method.
    genre2 = genre_factory.get_genre('Comedy')
    print("Genre: " + genre2.genre())