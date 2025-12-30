from Models.Abstractitem import AbstractItem
from Models.Fooditems import FoodItem
class FoodMenu(AbstractItem):
    def __init__(self, name):
        super().__init__(name)
        self.__FoodItems = []
    @property
    def FoodItems(self):
        return self.__FoodItems 
    @FoodItems.setter
    def FoodItems(self,items):
        self.__FoodItems = [item for item in items if isinstance(item, FoodItem)]