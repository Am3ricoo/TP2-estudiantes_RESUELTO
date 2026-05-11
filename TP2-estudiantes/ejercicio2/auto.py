class Auto():

    AUTO_ID=0

    def __init__(
            self, season: int, round:int, 
            race_name: str, driver_name:str, 
            constructor:str, position:int) -> None:
            
        self.AUTO_ID+=1
        self.numero = self.AUTO_ID
        self.season = season
        self.round = round
        self.race_name = race_name
        self.driver_name = driver_name
        self.constructor = constructor
        self.position = position

    def __str__(self)->str:
        return (f"Sesion: {self.season}, "
                f"Ronda: {self.round}), "
                f"Carrera: {self.race_name}, "
                f"Conductor: {self.driver_name}, "
                f"Constructor: {self.constructor} "
                f"Posision: {self.position}")
    
    def __repr__(self)-> str:
        return (f"Auto({self.season}, {self.round}, {self.race_name}, "
                f"{self.driver_name}, {self.constructor}, {self.position})")

    def __eq__(self, other)-> bool:
        if not isinstance(other, Auto): return NotImplemented
        return self.numero == other.numero


    