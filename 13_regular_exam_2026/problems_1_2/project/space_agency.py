from project.astronauts.base_astronaut import BaseAstronaut
from project.astronauts.engineer_astonaut import EngineerAstronaut
from project.astronauts.scientist_astronaut import ScientistAstronaut
from project.stations.base_station import BaseStation
from project.stations.maintenance_station import MaintenanceStation
from project.stations.research_station import ResearchStation


class SpaceAgency:
    def __init__(self):
        self.astronauts: list[BaseAstronaut] = []
        self.stations: list[BaseStation] = []

    def add_astronaut(self, astronaut_type: str, astronaut_id_number: str, astronaut_salary: float):
        valid_astronaut_types = ["EngineerAstronaut","ScientistAstronaut"]
        if astronaut_type not in valid_astronaut_types:
            raise ValueError("Invalid astronaut type!")
        if astronaut_id_number in [a.id_number for a in self.astronauts]:
            raise ValueError(f"{astronaut_id_number} has been already added!")
        if astronaut_type == "EngineerAstronaut":
            astronaut = EngineerAstronaut(astronaut_id_number, astronaut_salary)
        else:
            astronaut = ScientistAstronaut(astronaut_id_number, astronaut_salary)

        self.astronauts.append(astronaut)
        return f"{astronaut_id_number} is successfully hired as {astronaut_type}."




    def add_station(self, station_type: str, station_name: str):
        valid_stations = ["ResearchStation", "MaintenanceStation"]
        if station_type not in valid_stations:
            raise ValueError("Invalid station type!")
        if station_name in [s.name for s in self.stations]:
            raise ValueError(f"{station_name} has been already added!")
        if station_type == "ResearchStation":
            station = ResearchStation(station_name)
        else:
            station = MaintenanceStation(station_name)

        self.stations.append(station)
        return f"{station_name} is successfully added as a {station_type}."

    def assign_astronaut(self, station_name: str, astronaut_type: str):
        station = next((s for s in self.stations if s.name == station_name), None)
        astronaut = next((a for a in self.astronauts if a.specialization == astronaut_type), None)
        if not station:
            raise ValueError(f"Station {station_name} does not exist!")
        if not astronaut:
            raise ValueError("No available astronauts of the type!")

        if station.capacity == 0:
            return "This station has no available capacity."

        self.astronauts.remove(astronaut)
        station.astronauts.append(astronaut)
        station.capacity -= 1
        return f"{astronaut.id_number} was assigned to {station_name}."




    def train_astronauts(self, station: BaseStation, sessions_number: int):
        found_station = next(s for s in self.stations if s.name == station.name)
        for _ in range(sessions_number):
            for astronaut in found_station.astronauts:
                astronaut.train()
        total_stamina = sum(a.stamina for a in found_station.astronauts)
        return f"{station.name} astronauts have {total_stamina} total stamina after {sessions_number} training session/s."

    def retire_astronaut(self, station: BaseStation, astronaut_id_number: str):
        found_station = next(s for s in self.stations if s.name == station.name)
        astronaut = next((a for a in found_station.astronauts if a.id_number == astronaut_id_number), None)
        if not astronaut or astronaut.stamina == 100:
            return "The retirement process was canceled."
        found_station.astronauts.remove(astronaut)
        found_station.capacity += 1
        return f"Retired astronaut {astronaut_id_number}."


    def agency_update(self, min_value: float):
        for station in self.stations:
            station.update_salaries(min_value)

        result = [
            "*Space Agency Up-to-Date Report*",
            f"Total number of available astronauts: {len(self.astronauts)}",
            f"**Stations count: {len(self.stations)}; Total available capacity: {sum(s.capacity for s in self.stations)}**"
        ]

        sorted_stations = sorted(self.stations, key=lambda s: (-len(s.astronauts), s.name))
        for station in sorted_stations:
            result.append(station.status())
        return "\n".join(result)