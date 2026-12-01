import numpy as np

def parabola_return(a,b,c):
    domain = np.linspace(-2, 2, 50)
    for x in domain:
        yield a*x**2 + b*x + c

def findNearestPoint(points,x,y,z):
    dist = [np.sqrt((xp-x) ** 2 + (yp-y) ** 2 + (zp - z) ** 2) for xp, yp, zp in points]
    return np.argmin(dist)

def PopFarthestPoint(points,x,y,z):
    dist = [np.sqrt((xp - x) ** 2 + (yp - y) ** 2 + (zp - z) ** 2) for xp, yp, zp in points]
    return np.argmax(dist)

def diminishing_return(max):
    '''Функуция с убывающим значением'''
    domain = np.linspace(1,max, 200)
    for x in domain:
        yield max / x

def random_return(max):
    for it in range(0, 50):
        yield np.random.randint(1, max)

radius_type_func = {
    'diminishing': diminishing_return,
    'random': random_return
}

link_type_func = {
    'nearest': findNearestPoint,
    'farthest': PopFarthestPoint
}

child_count_func = {
    'parabola': parabola_return,
}

class Pangenome:
    def __init__(self, intensity_in_layer, link_type, radius_type, child_type_coef):
        self._intensity_in_layer = intensity_in_layer
        self._link_type = link_type
        self._radius_type = radius_type
        self._child_count_generator = parabola_return(*child_type_coef)

    link_type = property(lambda self: link_type_func[self._link_type])
    radius_type = property(lambda self: radius_type_func[self._radius_type])
    child_count = property(lambda self: next(self._child_count_generator))

class Genom:
    #genom = {'intensityInLayer': [], 'linkType': 'nearest', 'radiusType': ''}
    def __init__(self, intensity_in_layer, link_type, radius_type, child_type_coef):
        self._intensity_in_layer = intensity_in_layer
        self._link_type = link_type
        self._radius_type = radius_type
        self._child_count_generator = parabola_return(*child_type_coef)

    link_type = property(lambda self: link_type_func[self._link_type])
    radius_type = property(lambda self: radius_type_func[self._radius_type])
    child_count = property(lambda self: next(self._child_count_generator))
