# This project is to generate points to a quantifiable vector space.
# This is part of a broader work piece of Hathor.


# Remember: the intended Vector Space is of deltaX/X_0, NOT one of slippage.
# We wish for the \delta_X/X_0 not to exceed the stipulated limits.

from objects import *
from utils import *

N = 100      # Total number of transactions
U = 70       # Number of up-tx
ETA_PERCENTAGE = 5      # k*u = Dx/x0 < eta/2
ETA = ETA_PERCENTAGE/100
UP_LIMIT = ETA/2
DOWN_LIMIT = -ETA/2
D = N - U
AVG_U_PERCENTAGE = 0.05
AVG_D_PERCENTAGE = 0.04
AVG_U = AVG_D_PERCENTAGE/100 # Relative average
AVG_D = AVG_U_PERCENTAGE/100 # Relative average (remember it must be negative later)


# For hathor parameters
u = BaseVector(x_v=1, y_v=AVG_U)
d = BaseVector(x_v=1, y_v=-AVG_D)

space = Space(u, d, U, D)
space.upper_limit(up_limit=UP_LIMIT)
space.lower_limit(down_limit=DOWN_LIMIT)
count = space.count_exceeding_pairs()
print(count)
print('--')
print(len(space.grid.pairs))
print("================")
print(f"RATIO OF POINTS: {count/len(space.grid.pairs)}")
#print(f"Estimated Prob: {estimate_probability(N, U*AVG_U - D*AVG_D , ETA )}")
print("================")
space.plot_grid()

