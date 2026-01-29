from datetime import date
from decorators import logger
from my_logger import log_execution
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s"
)


class Human:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @log_execution()
    def info(self):
        print("My name is ", self.name, " with age ", self.age)

    @staticmethod
    def from_fathers_age(name, father_age, father_age_diff):
        age = date.today().year - father_age - father_age_diff
        return Human(name, age)

    @classmethod
    def from_birth_year(cls, name, birth_year):
        age = date.today().year - birth_year
        return cls(name, age)


class Man(Human):
    type = "Human"


sai = Man.from_fathers_age("Sai", 1956, 32)
sai.info()
# print("static method gen sai", isinstance(sai, Man))
#
gaurav = Man.from_birth_year("Gaurav", 1986)
gaurav.info()
# print("class method method gen Gaurav", isinstance(gaurav, Man))

# print("Sai details from static method", sai.age)
# print("Gaurav details from static method", gaurav.age)
