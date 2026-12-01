from module.classes import tree_class as tcl
from module.classes import genom_class as gen
import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
mpl.use("TkAgg")
_POPULARITY_CHANGE = 0.4
_X_CHANGE = 0.3
_Y_CHANGE = 0.3
_Z_CHANGE = 0.3
_MAX_CHILD = 2
_INTENSIVITY = 10
_NODE_COUNT = 100
_R_SPHERE = 100

X_GRID = np.linspace(-_R_SPHERE, _R_SPHERE, _INTENSIVITY)
Y_GRID = np.linspace(-_R_SPHERE, _R_SPHERE, _INTENSIVITY)
Z_GRID = np.linspace(-_R_SPHERE, _R_SPHERE, _INTENSIVITY)
X_GRID, Y_GRID, Z_GRID = np.meshgrid(X_GRID, Y_GRID, Z_GRID)



#mask = X_GRID ** 2 + Y_GRID ** 2 + Z_GRID ** 2 <= _R_SPHERE ** 2
#ax.scatter(X_GRID[mask], Y_GRID[mask], Z_GRID[mask])

X_GRID, Y_GRID , Z_GRID = [np.where(np.power(X_GRID, 2) + np.power(Y_GRID, 2) + np.power(Z_GRID, 2) <= _R_SPHERE ** 2, X_GRID, np.nan),
                           np.where(np.power(X_GRID, 2) + np.power(Y_GRID, 2) + np.power(Z_GRID, 2) <= _R_SPHERE ** 2, Y_GRID, np.nan),
                           np.where(np.power(X_GRID, 2) + np.power(Y_GRID, 2) + np.power(Z_GRID, 2) <= _R_SPHERE ** 2, Z_GRID, np.nan)]
def gnrMatrixSlc(change):
    return np.random.rand(_INTENSIVITY, _INTENSIVITY, _INTENSIVITY) < change

def gnrGridSlc():
    return [np.where(gnrMatrixSlc(_X_CHANGE) == False, np.nan, X_GRID),
        np.where(gnrMatrixSlc(_Y_CHANGE) == False, np.nan, Y_GRID),
        np.where(gnrMatrixSlc(_Z_CHANGE) == False, np.nan, Z_GRID)]

X_SLC, Y_SLC, Z_SLC = gnrGridSlc()


X = np.reshape(X_SLC, (-1))
Y = np.reshape(Y_SLC, (-1))
Z = np.reshape(Z_SLC, (-1))
coord_points = np.array([x for x in zip(X, Y, Z)])
coord_points = np.delete(coord_points, np.any(np.isnan(coord_points), axis=1), axis=0)
points = coord_points





intensity_in_layer = []
genom_list= [
gen.Genom(intensity_in_layer, 'nearest', 'diminishing', [np.random.randint(-2, 2),np.random.randint(-10, 10),np.random.randint(-10, 10)]),
gen.Genom(intensity_in_layer, 'nearest', 'random', [np.random.randint(-2, 2),np.random.randint(-10, 10),np.random.randint(-10, 10)]),
gen.Genom(intensity_in_layer, 'farthest', 'diminishing', [np.random.randint(-2, 2),np.random.randint(-10, 10),np.random.randint(-10, 10)])
]

tree_family_1 = tcl.FamilyOfTree(gen.Pangenome(intensity_in_layer, 'nearest', 'diminishing', [0.7,0,-0.7]))
tree_family_1.generateTree(tcl.TreeNode(*(0,0,-_R_SPHERE)), genom_list[0], 'Nearest_Dim')
tree_family_1.generateTree(tcl.TreeNode(*(0,0,-_R_SPHERE)), genom_list[1], 'Nearest_Ran')
tree_family_1.generateTree(tcl.TreeNode(*(0,0,-_R_SPHERE)), genom_list[2], 'farthest_Ran')
tree1 = tree_family_1.tree_list[0]
pair_point = [branch.get_pairPoint() for branch in tree1.byPassInDeepBranch()]

radius = [branch.radius for branch in tree1.byPassInDeepBranch()]

#fig = plt.figure()
print(tree_family_1.tree_list.shape[0])
fig = plt.figure(figsize=plt.figaspect(0.5))
tree_family_1.plot(fig)
plt.tight_layout()
plt.show()
