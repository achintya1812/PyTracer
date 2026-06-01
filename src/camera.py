import sys 
import math
import random
import concurrent.futures

from vector import Point3, Vec3, Color
from ray import Ray
from hittable import HitRecord
from interval import Interval
from color import write_color

filename = "../renders/final_render_parellel.ppm"

def degrees_to_radians(degrees):
    return degrees * (math.pi / 180)

class Camera:
    def __init__(self):
        self.aspect_ratio = 1.0
        self.image_width = 100
        self.image_height = 0
        self.camera_center = None 
        self.pixel00_location = None 
        self.pixel_delta_u = None 
        self.pixel_delta_v = None
        self.samples_per_pixel = 10
        self.pixel_samples_scale = 0.0
        self.max_depth = 10
        self.vertical_fov = 90
        self.lookfrom = Point3(0.0, 0.0, 0.0)
        self.lookat = Point3(0.0, 0.0, -1.0)
        self.vup = Vec3(0.0, 1.0, 0.0)
        self.defocus_angle = 0
        self.focus_distance = 10

    @staticmethod
    def render_row(args):
        j, cam, world = args
        row_colors = []

        for i in range(cam.image_width):
            pixel_color = Color(0, 0, 0)
            for _ in range(cam.samples_per_pixel):
                r = cam.get_ray(i, j)
                pixel_color += cam.ray_color(r, cam.max_depth, world)

            row_colors.append(pixel_color)

        return j, row_colors

    def render(self, world):
        self.initialize()

        row_args = [(j, self, world) for j in range(self.image_height)]

        print(f"Initializing CPU cores...", file=sys.stderr)
        
        results = []
        
        with concurrent.futures.ProcessPoolExecutor() as executor:
            for j, row_colors in executor.map(Camera.render_row, row_args):
                print(f"\rScanlines remaining: {self.image_height - j} ", file=sys.stderr, end="", flush=True)
                results.append(row_colors)

        print("\nWriting to file...", file=sys.stderr)
        with open(filename, "w") as img_file:
            header = "P3\n" + str(self.image_width) + " " + str(self.image_height) + "\n255\n"
            img_file.write(header)
            
            for row_colors in results:
                for pixel_color in row_colors:
                    write_color(self.pixel_samples_scale * pixel_color, output=img_file)

        print("\nGenerated image.", file=sys.stderr)

    def initialize(self):
        self.image_height = int(self.image_width / self.aspect_ratio)

        if self.image_height < 1:
            self.image_height = 1

        self.pixel_samples_scale = 1.0 / self.samples_per_pixel

        self.camera_center = self.lookfrom

        # focal_length  = (self.lookfrom - self.lookat).length()
        theta = degrees_to_radians(self.vertical_fov)
        h = math.tan(theta / 2)
        viewport_height = 2 * h * self.focus_distance
        actual_ratio = self.image_width / self.image_height
        viewport_width = viewport_height * actual_ratio

        # deifning the orthonormal basis vectors
        self.w = Vec3.unit_vector(self.lookfrom - self.lookat)
        self.u = Vec3.unit_vector(Vec3.cross(self.vup, self.w))
        self.v = Vec3.cross(self.w, self.u)

        viewport_u = viewport_width * self.u
        viewport_v = viewport_height * -self.v

        self.pixel_delta_u = viewport_u / self.image_width
        self.pixel_delta_v = viewport_v / self.image_height

        viewport_upper_left = self.camera_center - (self.focus_distance * self.w) - (viewport_u / 2) -  (viewport_v / 2)
        self.pixel00_location = viewport_upper_left + 0.5 * (self.pixel_delta_u + self.pixel_delta_v)

        defocus_radius = self.focus_distance * math.tan(degrees_to_radians(self.defocus_angle / 2.0))
        self.defocus_disk_u = self.u * defocus_radius
        self.defocus_disk_v = self.v * defocus_radius

    def get_ray(self, i, j):
        offset = self.sample_square()
        pixel_sample = self.pixel00_location + ((i + offset.x) * self.pixel_delta_u) + ((j + offset.y) * self.pixel_delta_v)

        if self.defocus_angle <= 0:
            ray_origin = self.camera_center

        else:
            ray_origin = self.defocus_disk_sample()

        ray_direction = pixel_sample - ray_origin

        r = Ray(ray_origin, ray_direction)
        return r

    def sample_square(self):
        # Returns the vector to a random point in the [-.5,-.5]-[+.5,+.5] unit square.
        return Vec3(random.random() - 0.5, random.random() - 0.5, 0)
    
    def defocus_disk_sample(self):
        p = Vec3.random_in_unit_disk()
        return self.camera_center + (p.x * self.defocus_disk_u) + (p.y * self.defocus_disk_v)

    def ray_color(self, r, depth, world):
        if depth <= 0:
            return Color(0, 0, 0)
        
        record = HitRecord()

        if world.hit(r, Interval(0.001, math.inf), record):
            is_scattered, attenuation, scattered_ray = record.material.scatter(r, record)

            if is_scattered:
                return attenuation * self.ray_color(scattered_ray, depth - 1, world)

            return Color(0, 0, 0)

        unit_direction = Vec3.unit_vector(r.direction)

        a = 0.5 * (unit_direction.y + 1.0)

        color_one = Color(1.0, 1.0, 1.0)
        color_two = Color(0.5, 0.7, 1.0)
        return (1.0 - a) * color_one + a * color_two