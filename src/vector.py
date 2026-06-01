import math 
import random

class Vec3:
    def __init__(self, x = 0.0, y = 0.0, z = 0.0):
        self.x = x
        self.y = y
        self.z = z

    def __describe__(self):
        return f"{self.x} {self.y} {self.z}"
    
    def __getitem__(self, i):
        if i == 0: return self.x
        if i == 1: return self.y
        if i == 2: return self.z
        raise IndexError("Vec3 index out of range")

    def __neg__(self):
        return Vec3(-self.x, -self.y, -self.z)
    
    def __add__(self, other):
        return Vec3(self.x + other.x, self.y + other.y, self.z + other.z)
    
    def __sub__(self, other):
        return Vec3(self.x - other.x, self.y - other.y, self.z - other.z)
    
    # for element-wise product and scalar product 
    # NOT a dot product 
    def __mul__(self, other):
        if isinstance(other, Vec3):
            return Vec3(self.x * other.x, self.y * other.y, self.z * other.z)
        
        return Vec3(self.x * other, self.y * other, self.z * other)
    
    # reverse multiplication
    def __rmul__(self, other):
        return self.__mul__(other)
    
    def __truediv__(self, other):
        return self * (1.0 / other)
    
    def length_squared(self):
        return self.x ** 2 + self.y ** 2 + self.z ** 2
    
    def length(self):
        return math.sqrt(self.length_squared())
    
    def near_zero(self):
        # returns True if vector is close to zero in all components
        s = 1e-8
        return (abs(self.x) < s) and (abs(self.y) < s) and (abs(self.z) < s)

    @staticmethod
    def unit_vector(v):
        return v / v.length()
    
    @staticmethod
    def dot(u, v):
        return (u.x * v.x) + (u.y * v.y) + (u.z * v.z)
    
    @staticmethod
    def cross(u, v):
        return Vec3(
            u.y * v.z - u.z * v.y,
            u.z * v.x - u.x * v.z,
            u.x * v.y - u.y * v.x
        )
    
    @staticmethod
    def random_vector(min_value=0.0, max_value=1.0):
        return Vec3(random.uniform(min_value, max_value), random.uniform(min_value, max_value), random.uniform(min_value, max_value))
    
    @staticmethod
    def random_unit_vector():
        while True:
            p = Vec3.random_vector(-1.0, 1.0)

            if p.length_squared() <= 1:
                return Vec3.unit_vector(p)
            
    @staticmethod 
    def random_on_hemisphere(normal):
        on_unit_sphere = Vec3.random_unit_vector()

        if Vec3.dot(on_unit_sphere, normal) > 0.0:
            return on_unit_sphere
        return -on_unit_sphere
    
    @staticmethod 
    def random_in_unit_disk():
        while True:
            p = Vec3(random.uniform(-1, 1), random.uniform(-1, 1), 0)

            if p.length_squared() < 1:
                return p
    
    @staticmethod
    def reflect(v, n):
        return v - 2 * Vec3.dot(v, n) * n
    
    @staticmethod
    def refract(uv, n, ratio):
        # uv: unit vector of the incident ray 
        # n: normal vector from the surface
        # ratio: ratio of the refractive indices of the two media
        cos_theta = min(Vec3.dot(-uv, n), 1.0)
        refracted_perpendicular = ratio * (uv + cos_theta * n)
        refracted_parallel = -math.sqrt(abs(1.0 - refracted_perpendicular.length_squared())) * n

        return refracted_perpendicular + refracted_parallel
    
Point3 = Vec3
Color = Vec3