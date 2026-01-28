from objects import *
from utils import *


def test_aleph() -> None:
    N = 10
    u = 1
    d = -1
    ax = 4
    L = 0
    print("Counting with aleph")
    print(aleph_function_discrete(L, N, u, d, ax ))
    print("Counting with aleph")
    print(aleph_function_discrete(L+1, N, u, d, ax ))
    print(aleph_function_discrete(L+2, N, u, d, ax ))
    print(aleph_function_discrete(L+3, N, u, d, ax ))
    print(aleph_function_discrete(L+4, N, u, d, ax ))
    print(aleph_function_discrete(L+5, N, u, d, ax ))
    print(aleph_function_discrete(L+6, N, u, d, ax ))
    print(aleph_function_discrete(L+7, N, u, d, ax ))
    #print(aleph_function_discrete(L+8, N, u, d, ax ))
    print("Counting with aleph")
    print(aleph_function_discrete(L-1, N, u, d, ax ))
    print(aleph_function_discrete(L-2, N, u, d, ax ))
    print(aleph_function_discrete(L-3, N, u, d, ax ))


def test_prob() -> None:
    N = 10
    u = 1
    d = -1
    ax = 4
    L1 = 5
    L2 = -1

    print(path_probability_discrete(L1, L2, N, u, d, ax))

def test_same_vector() -> None:
    pass

def test_parallel_vector() -> None:
    pass

def test_u_bigger_than_N() -> None:
    pass

def test_same_vector() -> None:
    pass

def test_same_vector() -> None:
    pass

def test_same_vector() -> None:
    pass

def test_all() -> None:

    N = 100      # Total number of transactions

    UP_LIMIT = N/5
    DOWN_LIMIT = -N/5   # Bug - bota no zero, não pinta.
    AVG_U = 1
    AVG_D = -1

    # Vamos fazer diferente: dado Y, achar U e D.

    AX = 10
    U = (N*AVG_D - AX)/(AVG_D - AVG_U)
    D = (N*AVG_U - AX)/(AVG_U - AVG_D)

    U = int(U)
    D = int(D)
    print(U)
    print(D)


    # For hathor parameters
    u = BaseVector(x_v=1, y_v=AVG_U)
    d = BaseVector(x_v=1, y_v=AVG_D)

    space = Space(u, d, U, D)
    space.upper_limit(up_limit=UP_LIMIT)
    space.lower_limit(down_limit=DOWN_LIMIT)
    count = space.count_exceeding_pairs()
    print(count)
    print('--')
    print(len(space.grid.pairs))
    print("================")
    print(f"PROB: {(path_probability_discrete(UP_LIMIT, DOWN_LIMIT, N, AVG_U, AVG_D, AX, U ))}")
    print("================")
    space.plot_grid()

test_prob()
test_all()