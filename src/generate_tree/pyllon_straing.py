import matplotlib.pyplot as plt
import numpy as np

plt.style.use('_mpl-gallery')
_INTENSIVITY = 10
_RADIUS = 1
alpha = 0
tehta = 0
r = 10

xp = np.linspace(0, 10, _INTENSIVITY)
yp = 0
zp = 0
psi = np.linspace(0, 2*np.pi, _INTENSIVITY)
X = xp#np.repeat(xp, _INTENSIVITY)
psi_grid, X = np.meshgrid(psi, X)
Y = np.cos(psi_grid)
Z = np.sin(psi_grid)
print(X.shape,Y.shape,Z.shape)
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

ax.plot_surface(X,Y,Z, alpha=0.5)

plt.show()
