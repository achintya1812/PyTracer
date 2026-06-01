from vector import Vec3, Point3, Color
from hittable_list import HittableList
from sphere import Sphere
from camera import Camera
from material import Lambertian, Metal, Dielectric

import time
import math
import random

def main():
    world = HittableList()

    # SCENE 1
    # center_sphere = Sphere(Point3(0, 0, -1), 0.5)
    # ground = Sphere(Point3(0, -100.5, -1), 100.0)

    # world.add(center_sphere)
    # world.add(ground)

    # SCENE 2
    # material_ground = Lambertian(Color(0.8, 0.8, 0.0))
    # material_center = Lambertian(Color(0.1, 0.2, 0.5))
    # material_left   = Dielectric(1.50)
    # material_bubble = Dielectric(1.00 / 1.50)
    # material_right  = Metal(Color(0.8, 0.6, 0.2), 1.0)

    # world.add(Sphere(Point3( 0.0, -100.5, -1.0), 100.0, material_ground))
    # world.add(Sphere(Point3( 0.0, 0.0, -1.0), 0.5, material_center))
    # world.add(Sphere(Point3(-1.0, 0.0, -1.0), 0.5, material_left))
    # world.add(Sphere(Point3(-1.0, 0.0, -1.0), 0.4, material_bubble))
    # world.add(Sphere(Point3( 1.0, 0.0, -1.0), 0.5, material_right))

    # SCENE 3
    # R = math.cos(math.pi / 4)
    # material_left = Lambertian(Color(0, 0, 1))
    # material_right = Lambertian(Color(1, 0, 0))

    # world.add(Sphere(Point3(-R, 0, -1), R, material_left))
    # world.add(Sphere(Point3(R, 0, -1), R, material_right))

    # FINAL SCENE
    ground_material = Lambertian(Color(0.5, 0.5, 0.5))
    world.add(Sphere(Point3(0, -1000, 0), 1000, ground_material))

    for a in range(-11, 11):
        for b in range(-11, 11):
            choose_material = random.random()
            center = Point3(a + 0.9 * random.random(), 0.2, b + 0.9 * random.random())

            if (center - Point3(4, 0.2, 0)).length() > 0.9:
                if choose_material > 0.8:
                    # diffuse materials
                    albedo = Color(random.random() * random.random(), random.random() * random.random(), random.random() * random.random())
                    sphere_material = Lambertian(albedo)
                    world.add(Sphere(center, 0.2, sphere_material))

                elif choose_material < 0.95:
                    # metal
                    albedo = Color(random.uniform(0.5, 1.0), random.uniform(0.5, 1.0), random.uniform(0.5, 1.0))
                    fuzz = random.uniform(0.0, 0.5)
                    sphere_material = Metal(albedo, fuzz)
                    world.add(Sphere(center, 0.2, sphere_material))

                else:
                    # glass
                    sphere_material = Dielectric(1.5)
                    world.add(Sphere(center, 0.2, sphere_material))

    material1 = Dielectric(1.5)
    world.add(Sphere(Point3(0.0, 1.0, 0.0), 1.0, material1))

    material2 = Lambertian(Color(0.4, 0.2, 0.1))
    world.add(Sphere(Point3(-4.0, 1.0, 0.0), 1.0, material2))

    material3 = Metal(Color(0.7, 0.6, 0.5), 0.0)
    world.add(Sphere(Point3(4.0, 1.0, 0.0), 1.0, material3))

    cam = Camera()
    cam.aspect_ratio = 16.0 / 9.0
    cam.image_width = 500
    cam.samples_per_pixel = 50
    cam.max_depth = 50

    cam.vertical_fov = 20
    cam.lookfrom = Point3(13.0, 2.0, 3.0)
    cam.lookat = Point3(0, 0, 0)
    cam.vup = Vec3(0.0, 1.0, 0.0)

    cam.defocus_angle = 0.6
    cam.focus_distance = 10.0

    print("Starting render...")
    start_time = time.perf_counter()

    cam.render(world)

    end_time = time.perf_counter()
    total_time = end_time - start_time
    print(f"Render completed in {total_time} seconds.")

if __name__ == "__main__":
    main()

