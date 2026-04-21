import AbstractFactory

import ABC

class FactoryProducer(ABC):
    @staticmethod
    def get_factory(choice):
        if choice == 'MovieType':
            return MovieFactory()
        elif choice == 'Genre':
            return GenreFactory()
        else:
            return None