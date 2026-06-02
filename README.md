# PyTracer 

**Pytracer** is a CPU-based ray tracer written completely in object-oriented Python 3 to simulate the physics of light and generate photorealistic images. This project is based on Part 1 of Peter Shirley's famous series on ray tracing - **[Ray Tracing in One Weekend](https://raytracing.github.io/books/RayTracingInOneWeekend.html)**. The ray tracer outputs images in PPM format. 

##  Table of Contents 

- [PyTracer](#pytracer)
  - [Table of Contents](#table-of-contents)
  - [Installation and Usage](#installation-and-usage)
    - [Prerequisites](#prerequisites)
    - [Running the Engine](#running-the-engine)
  - [Features](#features)
  - [TODO](#todo)
  - [Demo Images](#demo-images)
  - [References](#references)

## Installation and Usage

This project is built purely in Python 3 using the standard library. There are no external graphics APIs, game engines, or third-party dependencies (like NumPy or PIL) required to run the engine.

### Prerequisites
* **Python 3.x** installed on your system.

### Running the Engine

**Clone the repository:**
   ```bash
   git clone [https://github.com/achintya1812/PyTracer.git](https://github.com/achintya1812/PyTracer.git)
   cd PyTracer

   cd src

   python main.py
   ```

The rendered .ppm images can be viewed using an online PPM viewer or converted to PNG or JPEG formats. 

## Features 

- Three material types: Lambertian (diffuse materials), Metal and Dielectric (glass-like materials)
- Anti-aliasing and depth of field effects 
- Concurrency through the concurrent.futures python library (decreased render time by 4.76X with a render time of around 47.8 minutes on a Quad-core Intel Core i5-11300H)

## TODO

- Implement Part 2 of the book (Ray Tracing in One Weekend) which includes image texture mapping, perlin noise generation, emissive objects and optimizations through BVH (Bounding Volume Hierarchy)
- Command line interface to allow users set render parameters 
- Long term goal: running a basic ray tracer on a GPU through CUDA 

## Demo Images 

![Final Render](renders/final_render_parallel.png)

## References

- Part 1 of [Ray Tracing in One Weekend](https://raytracing.github.io/books/RayTracingInOneWeekend.html)

