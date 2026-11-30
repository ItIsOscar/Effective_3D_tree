import numpy as np
from . import genom_class as gen
_R_SPHERE = 100
_INTENSIVITY = 10
SIZE_OF_CUBE = [-_R_SPHERE, _R_SPHERE, -_R_SPHERE, _R_SPHERE, -_R_SPHERE, _R_SPHERE]

class FamilyOfTree:
    points_list = np.array([])
    points_tmp = np.array([])
    tree_list = np.array([])

    def plot(self, fig):
        for i in range(0, self.tree_list.size):
            ax = fig.add_subplot(1, self.tree_list.size, i+1, projection='3d')
            self.tree_list[i].plot(ax)
        return fig

    def addTree(self, Tree):
        self.tree_list = np.append(self.tree_list, Tree)

    def generatePoints(self):
        X_SLC, Y_SLC, Z_SLC = self.gnrGridSlc(*self.generateCubeGrid(*SIZE_OF_CUBE, num=_INTENSIVITY))
        X = np.reshape(X_SLC, (-1))
        Y = np.reshape(Y_SLC, (-1))
        Z = np.reshape(Z_SLC, (-1))
        self.points_list = np.array([x for x in zip(X, Y, Z)])
        self.points_list = np.delete(self.points_list, np.any(np.isnan(self.points_list), axis=1), axis=0)

    def gnrMatrixSlc(self, change, num = 10):
        return np.random.rand(num, num, num) < change

    def gnrGridSlc(self,X_GRID, Y_GRID, Z_GRID):
        return [np.where(self.gnrMatrixSlc(0.3, num=_INTENSIVITY) == False, np.nan, X_GRID),
                np.where(self.gnrMatrixSlc(0.3, num=_INTENSIVITY) == False, np.nan, Y_GRID),
                np.where(self.gnrMatrixSlc(0.3, num=_INTENSIVITY) == False, np.nan, Z_GRID)]

    def generateCubeGrid(self,xs, xe, ys, ye, zs, ze, num = 50):
        X_GRID = np.linspace(xs, xe, num)
        Y_GRID = np.linspace(ys, ye, num)
        Z_GRID = np.linspace(zs, ye, num)
        return np.meshgrid(X_GRID, Y_GRID, Z_GRID)

    def generateSphereGrid(Radius):  # TODO:
        return [np.where(np.power(X_GRID, 2) + np.power(Y_GRID, 2) + np.power(Z_GRID, 2) <= _R_SPHERE ** 2, X_GRID,
                         np.nan),
                np.where(np.power(X_GRID, 2) + np.power(Y_GRID, 2) + np.power(Z_GRID, 2) <= _R_SPHERE ** 2, Y_GRID,
                         np.nan),
                np.where(np.power(X_GRID, 2) + np.power(Y_GRID, 2) + np.power(Z_GRID, 2) <= _R_SPHERE ** 2, Z_GRID,
                         np.nan)]

    def generateTree(self, root, genomTree, label="Tree"):
        tree = Tree(root, genomTree, self, label)
        self.putPointsInTree(tree)
        self.addTree(tree)

    def putPointsInTree(self, tree):
        radius_generator = tree.genom.radius_type(10)
        self.points_tmp = np.copy(self.points_list)
        self.recursive_putPointsInTree(tree.genom, tree.root, radius_generator)
        if self.points_tmp.shape[0] != 0:
            for point in self.points_tmp:
                pass  # TODO: доделать вариант, когда по условия соединения не берет все точки

    def recursive_putPointsInTree(self, genomTree, treeNode, radius_gen, ):
        while self.points_tmp.shape[0] != 0 and treeNode.branches.shape[0] <= genomTree.child_count:
            ind = genomTree.link_type(self.points_tmp, treeNode.x, treeNode.y, treeNode.z)
            treeNode.addChild(*(self.points_tmp[ind]), next(radius_gen))
            self.points_tmp = np.delete(self.points_tmp, ind, axis=0)
        if self.points_tmp.shape[0] != 0:
            for child in treeNode.byPassChilds():
                self.recursive_putPointsInTree(genomTree, child, radius_gen)

    def __init__(self, genomFamily):
        self.genomFamily = genomFamily
        self.generatePoints()

class Tree:
    def plot(self, ax):
        ax.set_title(self.label)
        ax.set_box_aspect([1, 1, 1])
        ax.grid(True)
        def getCoordLine(x0, y0, z0, x1, y1, z1, intensity=50):
            return np.linspace(x0, x1, intensity), np.linspace(y0, y1, intensity), ((np.linspace(x0, x1,
                                                                                                 intensity) - x0) * (
                                                                                                z1 - z0)) / (
                                                                                               x1 - x0) + z0

        def data_for_cylinder_along_line(x0, y0, z0, x1, y1, z1, radius, intensity=50):
            theta = np.linspace(0, 2 * np.pi, _INTENSIVITY)
            XL, YL, ZL = getCoordLine(x0, y0, z0, x1, y1, z1, _INTENSIVITY)
            theta_grid, XL = np.meshgrid(theta, XL)
            YL = radius * np.sin(theta_grid) + np.repeat(YL[:, np.newaxis], _INTENSIVITY, axis=1)
            ZL = radius * np.cos(theta_grid) + np.repeat(ZL[:, np.newaxis], _INTENSIVITY, axis=1)
            return XL, YL, ZL
        branches = self.byPassInDeepBranch()
        radius = [branch.radius for branch in branches]
        pair_point = [branch.get_pairPoint() for branch in branches]
        ax.scatter(self.family.points_list[:, 0], self.family.points_list[:, 1], self.family.points_list[:, 2])
        for pair in pair_point:
            ax.plot(pair[..., 0], pair[..., 1], pair[..., 2])
        for pair, r in zip(pair_point, radius):
            ax.plot_surface(
                *data_for_cylinder_along_line(pair[0, 0], pair[0, 1], pair[0, 2], pair[1, 0], pair[1, 1], pair[1, 2],r), alpha=0.5)


    def byPassInDeepBranch(self):
        '''Создает генератор, при вызове которого возращает следующий ветку дерева прохода в глубину'''
        storage = []
        for branch in self.root.branches:
            self.__recursive_byPassInDeepBranch(storage , branch.second_Node)
        return storage

    def __recursive_byPassInDeepBranch(self, storage, treeNode):
            for branch in treeNode.branches:
                self.__recursive_byPassInDeepBranch(storage, branch.second_Node)
            storage += [treeNode.parent]

    def byPassInWidthBranch(self):
        '''Создает генератор, при вызове которого возращает следующий ветку дерева прохода в ширину'''


    def __init__(self, root, genom, family, label='Tree'):
        self.root = root
        self.genom = genom
        self.family = family
        self.label = label

class TreeNode:
    branches = np.array([])

    def byPassChilds(self):

        return [branch.second_Node for branch in self.branches]
#        for branch in self.branches:
#            yield branch.second_Node

    def addBranch(self, treeNode, radius: float):
        np.append(self.branches(Branch(self, treeNode, radius)))

    def addChild(self, x,y,z, radius: float):
        treeNode = TreeNode(x,y,z)
        branch = Branch(self,  treeNode, radius)
        treeNode.parent = branch
        self.branches = np.append(self.branches, branch)

    def deleteBranch(self):
        pass

    def __init__(self, x, y, z, parent = None):
        self.x, self.y, self.z = x,y,z
        self.parent = parent

    def __eq__(self, value: object) -> bool:
        if isinstance(value, TreeNode):
            return True if self.x == value.x and self.y == value.y and self.z == value.z else False
        else:
            return False

class Branch:

    def get_firstPoint(self):
        return np.array([self.first_Node.x, self.first_Node.y, self.first_Node.z])

    def get_SecondPoint(self):
        return np.array([self.second_Node.x, self.second_Node.y, self.second_Node.z])

    def get_pairPoint(self):
        return np.array([self.get_firstPoint(), self.get_SecondPoint()])

    def __init__(self, first_Node: TreeNode, second_Node: TreeNode, radius: float):
        self.first_Node = first_Node
        self.second_Node = second_Node
        self.radius = radius

    def __eq__(self, value: object) -> bool:
        if isinstance(value, Branch):
            return True if self.first_Node == value.first_Node and self.second_Node == value.second_Node else False
        else:
            return False