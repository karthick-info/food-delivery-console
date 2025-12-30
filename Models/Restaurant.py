from Models.Abstractitem import AbstractItem
from Models.FoodMenu import FoodMenu
class Restaurant(AbstractItem):
    def __init__(self, name, rating, location, offer):
        super().__init__(name, rating)
        self.Location = location
        self.Offer = offer
        self.FoodMenus = []
    @property
    def FoodMenus(self):
        return self.__FoodMenus 
    @FoodMenus.setter
    def FoodMenus(self,items):
        self.__FoodMenus = [item for item in items if isinstance(item, FoodMenu)]