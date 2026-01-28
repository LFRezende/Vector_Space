import numpy as np
from matplotlib import pyplot as plt

PRECISION: float = 1e-60

class BaseVector:

    x_coordinate: float
    y_coordinate: float

    def __init__(self, x_v: float = 1, y_v: float = 1) -> None:
        """
        Instantiates BASE VECTOR.
        For our purposes, x_v usually is 1.
        
        :param self: Description
        :param x_v: Description
        :type x_v: float
        :param y_v: Description
        :type y_v: float
        """
        if x_v*y_v == 0:
            raise ValueError("BaseVector: Null vector not allowed.")
        self.x_coordinate = x_v
        self.y_coordinate = y_v
    

class Grid_Obj:
    def __init__(self, x_values: list, y_values: list, grid: list[list]) -> None:

        self.x_values = x_values
        self.y_values = y_values
        self.pairs = grid
        return
    


class Space:

    u_vector: BaseVector
    d_vector: BaseVector
    grid: Grid_Obj
    up_threshold: float | None
    down_threshold: float | None

    def __init__(self, u: BaseVector, d: BaseVector, max_u: int, max_d: int) -> None:

        # Get vector base
        self.is_base_valid(u, d)
        self.u_vector = u
        self.d_vector = d

        # Build grid space
        _grid = self.build_or_update_grid(max_u, max_d)
        self.grid = _grid

        self.up_threshold = None
        self.down_threshold = None


    def is_base_valid(self, u: BaseVector, d: BaseVector, precision: float = PRECISION) -> None:
        """
        Returns True if u and v are capable of build a vector subspace.
        Returns False otherwise.
        
        :param self: Description
        :param u: Description
        :type u: BaseVector
        :param d: Description
        :type d: BaseVector
        """
        # X_coordinates of U and D
        x_u: float = u.x_coordinate
        x_d: float = d.x_coordinate

        # Y coordinates of U and D
        y_u: float = u.y_coordinate
        y_d: float = d.y_coordinate

        # Vectors are not capable of build space if parallel.
        if x_u == 0:
            if x_d == 0:
                raise ValueError("Space: both vectors cannot have x == 0")
            # Both x's are not zero at the same time
            # Null vector impossible at definition
            return True

        if y_u/x_u == y_d/x_d:
            raise Exception("Vector Base: Impossible to generate space - U and D are parallel.")
    
    def build_or_update_grid(self, max_u: int, max_d: int) -> Grid_Obj:
        """
        Creates the pairs of P = (x_p, y_p) on the grid, from 0 to max.

        x_p = alpha*x_u + beta*x_d
        y_p = alpha*y_u + beta*y_d
        
        :param self: Description
        :param max_u: Description
        :type max_u: int
        :param max_d: Description
        :type max_d: int
        """
        if max_u <= 0:
            raise ValueError("max_u cannot be zero nor negative")
        if max_d <= 0:
            raise ValueError("max_d cannot be zero nor negative")

        x_values: list = []
        y_values: list = []
        pairs: list[list] = []

        # Coordinate extraction
        x_u = self.u_vector.x_coordinate
        x_d = self.d_vector.x_coordinate
    
        y_u = self.u_vector.y_coordinate
        y_d = self.d_vector.y_coordinate

        # For now not interested in efficiency, let's do two for loops and then we optimize it.
        for a in range(0, max_u + 1):
            for b in range(0, max_d + 1):
                # Build x_p and store it
                x_p = a*x_u + b*x_d
                x_values.append(x_p)

                # Build y_p and store it
                y_p = a*y_u + b*y_d
                y_values.append(y_p)

                # Store both as a pair
                obj = (x_p, y_p)
                pairs.append(obj)

        x_values.sort()
        y_values.sort()
    
        print(x_values)
        print(y_values)
        print(pairs)
        grid = Grid_Obj(x_values, y_values, pairs)
        return grid
    
    def upper_limit(self, up_limit: float) -> None:

        if self.down_threshold == 0:
            if up_limit == 0:
                raise ValueError("Space: up_limit cannot be zero.")

        self.up_threshold = up_limit
    
    def lower_limit(self, down_limit: float) -> None:

        if self.up_threshold == 0:
            if down_limit == 0:
                raise ValueError("Space: down_limit cannot be zero")
        
        self.down_threshold = down_limit

    def count_exceeding_pairs(self) -> None:
        pairs = self.grid.pairs
        up_lim = self.up_threshold
        down_lim = self.down_threshold

        if up_lim is None:
            return
        if down_lim is None:
            return
        
        total = len(pairs)
        count = 0
        for each in pairs:
            y = each[-1]
    
            if y > up_lim:
                count += 1
            if y < down_lim:
                count += 1
        return count

    def plot_grid(self, plt_thresholds: bool = True) -> None:

        pairs = self.grid.pairs

        if len(pairs) > 1000000:
            raise Exception("Space: Amount of pairs is too big for plotting.")
        
        plt.figure(figsize=(8, 6))
        plt.grid(True)
        if plt_thresholds:
            up = None
            down = None

            x_min = self.grid.x_values[0]
            x_max = self.grid.x_values[-1]

            if self.up_threshold is not None:
                up = self.up_threshold
                plt.plot([x_min, x_max], [up, up], color='red', linewidth=2, label='Slippage Threshold')

            if self.down_threshold is not None:
                down = self.down_threshold
                plt.plot([x_min, x_max], [down, down], color='red', linewidth=2, label='' if up else 'Slippage Threshold' )
    
        count = 0
        for each in pairs:
            x = each[0]
            y = each[1]
            if count == 0:
                plt.plot(x, y, 'o', color='green', label="Start")
                count += 1
                continue
            if count == len(pairs) - 1:
                plt.plot(x, y, 'o', color='coral', label="End")
                break

            # Need to format this better eventually.
            if up and down:
                plt.plot(x, y, '*', color='orange' if y > up or y < down else 'blue')

            if up and not down:
                plt.plot(x, y, '*', color='orange' if y > up else 'blue')

            if not up and down:
                plt.plot(x, y, '*', color='orange' if y < down else 'blue') 
            
            if not up and not down:
                plt.plot(x, y, '*', color='blue')
            
            count += 1

        plt.legend()
        plt.xlabel('Transaction Number', fontsize=13, fontweight='bold')
        plt.ylabel('Token Yield / X0', fontsize=13, fontweight='bold')
        plt.xticks(fontsize=13,fontweight='bold')
        plt.yticks(fontsize=13,fontweight='bold')
        plt.minorticks_on()
        plt.show()


    def plot_two_grids(self, plt_thresholds: bool) -> None:
        
        pairs = self.grid.pairs

        if len(pairs) > 1000000:
            raise Exception("Space: Amount of pairs is too big for plotting.")
        
        fig, ax = plt.subplots(1, 2, figsize=(8, 6))
        ax[0, 1]
        plt.grid(True)
        if plt_thresholds:
            up = None
            down = None

            x_min = self.grid.x_values[0]
            x_max = self.grid.x_values[-1]

            if self.up_threshold is not None:
                up = self.up_threshold
                plt.plot([x_min, x_max], [up, up], color='red', linewidth=2, label='Slippage Threshold')

            if self.down_threshold is not None:
                down = self.down_threshold
                plt.plot([x_min, x_max], [down, down], color='red', linewidth=2, label='' if up else 'Slippage Threshold' )
    
        count = 0
        for each in pairs:
            x = each[0]
            y = each[1]
            if count == 0:
                plt.plot(x, y, 'o', color='green', label="Start")
                count += 1
                continue
            if count == len(pairs) - 1:
                plt.plot(x, y, 'o', color='coral', label="End")
                break

            # Need to format this better eventually.
            if up and down:
                plt.plot(x, y, '*', color='orange' if y > up or y < down else 'blue')

            if up and not down:
                plt.plot(x, y, '*', color='orange' if y > up else 'blue')

            if not up and down:
                plt.plot(x, y, '*', color='orange' if y < down else 'blue') 
            
            if not up and not down:
                plt.plot(x, y, '*', color='blue')
            
            count += 1

        plt.legend()
        plt.xlabel('Transaction Number', fontsize=13, fontweight='bold')
        plt.ylabel('Token Yield / X0', fontsize=13, fontweight='bold')
        plt.xticks(fontsize=13,fontweight='bold')
        plt.yticks(fontsize=13,fontweight='bold')
        plt.minorticks_on()
        plt.show()
        
