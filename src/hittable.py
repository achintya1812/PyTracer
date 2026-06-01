from abc import ABC, abstractmethod
from ray import Ray
from vector import Vec3

class HitRecord:
    def __init__(self):
        self.p = None
        self.normal = None 
        self.t = 0.0
        self.front_face = False
        self.material = None

    def set_face_normal(self, r, outward_normal):
        if Vec3.dot(r.direction, outward_normal) > 0.0:
            self.normal = -outward_normal
            self.front_face = False

        else:
            self.normal = outward_normal
            self.front_face = True

class Hittable(ABC):
    @abstractmethod
    def __init__(self, r, ray_interval, record):
        pass
