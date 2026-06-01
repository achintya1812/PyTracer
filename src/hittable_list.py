from hittable import Hittable, HitRecord
from vector import * 
from interval import Interval 

class HittableList(Hittable):
    def __init__(self,  obj=None):
        self.objects = []

        if obj is not None:
            self.add(obj)

    def clear(self):
        self.objects.clear()

    def add(self, obj):
        self.objects.append(obj)

    def hit(self, r, ray_interval, record):
        temp_record = HitRecord()
        hit_anything = False
        closest_so_far = ray_interval.max

        for obj in self.objects:
            if obj.hitting(r, Interval(ray_interval.min, closest_so_far) ,temp_record):
                hit_anything = True 
                closest_so_far = temp_record.t

                record.t = temp_record.t
                record.p = temp_record.p
                record.normal = temp_record.normal
                record.front_face = temp_record.front_face
                record.material = temp_record.material

        return hit_anything