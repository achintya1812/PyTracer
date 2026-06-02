import math 
class Interval:
    def __init__(self, min_value=math.inf, max_value=math.inf):
        self.min = min_value
        self.max = max_value

    def size(self):
        return self.max - self.min
    
    def contains(self, x):
        return self.min <= x <= self.max 
    
    def surrounds(self, x):
        return self.min < x < self.max 
    
    def clamp(self, x):
        if x < self.min:
            return self.min 
        
        if x > self.max:
            return self.max 
        
        return x
    
# contains nothing
Interval.empty = Interval(math.inf, -math.inf)
# contains everything
Interval.universe = Interval(-math.inf, math.inf)
