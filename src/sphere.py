import math

from vector import Vec3
from hittable import Hittable 
from material import Material


class Sphere(Hittable):
    def __init__(self, center, radius, material):
        self.center = center
        self.radius = max(0.0, radius)
        self.material = material

    def hitting(self, r, ray_interval, record):
        oc = self.center - r.origin
        a = r.direction.length_squared()
        h = Vec3.dot(r.direction, oc)
        c = oc.length_squared() - (self.radius ** 2)
        D = h**2 - a * c 

        if D < 0:
            return False
        
        root_D = math.sqrt(D)
        t = (h - root_D) / a

        if not ray_interval.surrounds(t):
            t = (h + root_D) / a

            if not ray_interval.surrounds(t):
                return False
            
        record.t = t
        record.p = r.at(record.t)
        outward_normal = (record.p - self.center) / self.radius 
        record.set_face_normal(r, outward_normal)
        record.material = self.material

        return True 
    