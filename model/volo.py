from dataclasses import dataclass

@dataclass
class Volo:
    ORIGIN_AIRPORT_ID: int
    DESTINATION_AIRPORT_ID: int
    n_voli: int

    def __str__(self):
        return f"{self.ORIGIN_AIRPORT_ID} {self.DESTINATION_AIRPORT_ID}"

    def __hash__(self):
        return hash(self.ORIGIN_AIRPORT_ID)