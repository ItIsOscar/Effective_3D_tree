import matplotlib.pyplot as plt
import numpy as np

plt.style.use('_mpl-gallery')
_INTENSIVITY = 20
_RADIUS = 5

x0,y0,z0 = (0,0,0)
x1,y1,z1 = (5,5,5)
theta = np.linspace(0, 2*np.pi, _INTENSIVITY)

def getCoordLine(x0,y0,z0,x1,y1,z1, intensity = 50):
    return np.linspace(x0,x1,intensity), np.linspace(y0,y1,intensity), ((np.linspace(x0,x1,intensity)- x0) * (z1 - z0)) / (x1 - x0)


def data_for_cylinder_along_line(x0,y0,z0,x1,y1, z1, radius, intensity = 50):
    theta = np.linspace(0, 2 * np.pi, _INTENSIVITY)
    XL, YL, ZL = getCoordLine(x0, y0, z0, x1, y1, _INTENSIVITY)
    theta_grid, XL = np.meshgrid(theta, XL)
    print(np.repeat(YL[:,np.newaxis], _INTENSIVITY, axis=1).shape, theta_grid.shape)
    YL = radius * np.sin(theta_grid) + np.repeat(YL[:,np.newaxis], _INTENSIVITY, axis=1)
    ZL = radius * np.cos(theta_grid) + np.repeat(ZL[:,np.newaxis], _INTENSIVITY, axis=1)
    return XL,YL,ZL


fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot(XL,YL,ZL, alpha = 0.5)
#ax.plot([x0,x1], [y0,y1], [z0, z1], alpha=0.5)

plt.show()
