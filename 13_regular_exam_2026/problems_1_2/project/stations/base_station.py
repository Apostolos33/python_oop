from abc import ABC, abstractmethod
from project.astronauts.base_astronaut import BaseAstronaut
import re

NAME_PATTERN = r"[A-Za-z0-9-]+"

class BaseStation(ABC):
    def __init__(self, name: str, capacity: int):
        self.name = name
        self.capacity = capacity
        self.astronauts: list[BaseAstronaut] = []

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if not isinstance(value, str) or not re.fullmatch(NAME_PATTERN, value):
            raise ValueError("Station names can contain only letters, numbers, and hyphens!")
        self.__name = value

    @property
    def capacity(self):
        return self.__capacity

    @capacity.setter
    def capacity(self, value):
        if value < 0:
            raise ValueError("A station cannot have a negative capacity!")
        self.__capacity = value

    def calculate_total_salaries(self):
        total_salaries = sum(a.salary for a in self.astronauts)
        return f'{total_salaries:.2f}'

    def status(self):
        if not self.astronauts:
            return f"Station name: {self.name}; Astronauts: N/A; Total salaries: 0.00"
        sorted_astronauts = sorted(self.astronauts, key=lambda a:a.id_number)
        astronauts_ids_as_string = [str(a.id_number) for a in sorted_astronauts]
        return f"Station name: {self.name}; Astronauts: {' #'.join(astronauts_ids_as_string)}; Total salaries: {self.calculate_total_salaries()}"

    @abstractmethod
    def update_salaries(self, min_value: float):
        pass






