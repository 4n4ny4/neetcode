class Coffee(ABC):
    @abstractmethod
    def getCost(self):
        pass

class SimpleCoffee(Coffee):
    def getCost(self):
        return 1.1

class CoffeeDecorator(Coffee):
    def __init__(self, decoratedCoffee):
        self.decoratedCoffee = decoratedCoffee

    def getCost(self):
        return self.decoratedCoffee.getCost()

class MilkDecorator(CoffeeDecorator):
    # Implement the Milk decorator
    def __init__(self, coffee):
        self.cost = coffee.getCost()
        self.cost += 0.5
        self.coffee = CoffeeDecorator
    def getCost(self):
        return self.cost
        
class SugarDecorator(CoffeeDecorator):
    # Implement the Sugar decorator
    def __init__(self, coffee):
        self.cost = coffee.getCost()
        self.cost += 0.2
    def getCost(self):
        return self.cost
class CreamDecorator(CoffeeDecorator):
    # Implement the Cream decorator
    def __init__(self, coffee):
        self.cost = coffee.getCost()
        self.cost += 0.7
    def getCost(self):
        return self.cost
