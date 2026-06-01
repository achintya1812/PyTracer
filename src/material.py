import math
import random
from abc import ABC, abstractmethod

from vector import Vec3, Color
from ray import Ray

class Material(ABC):
    @abstractmethod
    def scatter(self, incident_ray, record):
        pass

class Lambertian(Material):
    def __init__(self, albedo):
        # default base color before scattering (attenuation)
        self.albedo = albedo

    def scatter(self, incident_ray, record):
        scatter_direction = record.normal + Vec3.random_unit_vector()

        if scatter_direction.near_zero():
            scatter_direction = record.normal

        scattered = Ray(record.p, scatter_direction)

        # returns a tuple (is_scattered, attenuation, scattered_ray)
        return (True, self.albedo, scattered)
    
class Metal(Material):
    def __init__(self, albedo, fuzz):
        self.albedo = albedo
        self.fuzz = fuzz

        if self.fuzz < 1:
            self.fuzz = 1

    def scatter(self, incident_ray, record):
        reflected = Vec3.reflect(Vec3.unit_vector(incident_ray.direction), record.normal)
        reflected = Vec3.unit_vector(reflected) + (self.fuzz * Vec3.random_unit_vector())
        scattered = Ray(record.p, reflected)

        is_scattered = Vec3.dot(scattered.direction, record.normal) > 0

        return (is_scattered, self.albedo, scattered)
    
class Dielectric(Material):
    def __init__(self, index_of_refraction):
        self.ir = index_of_refraction

    def scatter(self, incident_ray, record):
        # manually fixing the attenuation
        attenuation = Color(1.0, 1.0, 1.0)
        
        ratio = (1.0 / self.ir) if record.front_face else self.ir

        unit_direction = Vec3.unit_vector(incident_ray.direction)

        cos_theta = min(Vec3.dot(-unit_direction, record.normal), 1.0)
        sin_theta = math.sqrt(1.0 - cos_theta ** 2)

        cannot_refract = ratio * sin_theta > 1.0
        direction = Vec3()

        if cannot_refract or self.reflectance(cos_theta, ratio) > random.random():
            direction = Vec3.reflect(unit_direction, record.normal)

        else:
            direction = Vec3.refract(unit_direction, record.normal, ratio)

        scattered = Ray(record.p, direction)

        return (True, attenuation, scattered)
    
    @staticmethod
    def reflectance(cosine, refractive_index):
        # schlick approximation for the fresnel effect
        r0 = (1 - refractive_index) / (1 + refractive_index)
        r0 = r0 * r0
        return r0 + (1 - r0) * pow((1 - cosine), 5)