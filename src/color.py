import sys 
import math

from vector import Color
from interval import Interval

def linear_to_gamma(linear_component):
    # applies gamma correction
    if (linear_component > 0):
        # we use the square root as an approximation 
        return math.sqrt(linear_component)
    
    return 0

def write_color(pixel_color, output=sys.stdout):
    r = pixel_color.x
    g = pixel_color.y
    b = pixel_color.z

    r = linear_to_gamma(r)
    g = linear_to_gamma(g)
    b = linear_to_gamma(b)

    intensity = Interval(0.000, 0.999)
    ir = int(256 * intensity.clamp(r))
    ig = int(256 * intensity.clamp(g))
    ib = int(256 * intensity.clamp(b))


    color_output = str(ir) + " " + str(ig) + " " + str(ib) + "\n"
    print(color_output, file=output)