""" Class for representing particles and their states. """

from numpy import array, isfinite, ndarray
from numpy.linalg import norm

class Particle:
    """ Instances represent individual particles involved in simulation. Information about their mass, position, velocity are stored here. """
    def __init__(self, id: int, mass: float, initial_position: list[float,], initial_velocity: list[float,]) -> None:
        if id < 0:
            raise ValueError("ID must be a positive integer.")
        self.id = id

        if (mass <= 0):
            raise ValueError("Mass must be greater than 0.")
        self.mass = mass

        if not isfinite(norm(initial_position)):
            raise ValueError("Starting distance is too large!")

        if not isfinite(norm(initial_velocity)):
            raise ValueError("Starting speed is too large!")
        
        if not (len(initial_position) == len(initial_velocity) == 3):
            raise TypeError("State variables are not 3 dimensional.")
        
        self.position = array(initial_position)
        self.velocity = array(initial_velocity)
        self.acceleration = None
        
    def momentum(self) -> ndarray:
        return self.mass*self.velocity
    