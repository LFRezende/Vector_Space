import numpy as np
from scipy.special import factorial, gamma

def estimate_probability(N: int, x_frac: float, limit: float ) -> None:
    """
    Returns probability of burst in percentage
    
    :param N: Description
    :type N: int
    :param x_frac: Description
    :type x_frac: float
    :param limit: Description
    :type limit: float
    """
    dx = x_frac
    L = limit

    a = np.sqrt((N**2 - (dx)**2)/(N**2 - (dx + L)**2))
    B_up = ((N + dx)**((N + dx)/2))*((N - dx)**((N - dx)/2))
    B_down = ((N + dx + L)**((N + dx + L)/2))*((N - dx - L)**((N - dx - L)/2))

    P = (1 - a*B_up/B_down)*100

    return P

def aleph_function_discrete(Limit: int, N: int, mu_U: int, mu_D: int, ax_X0: int) -> None:
    a = (mu_D*N - (ax_X0 - 2*Limit))/(mu_D - mu_U)
    b = (mu_U*N - (ax_X0 - 2*Limit))/(mu_U - mu_D)

    """
        if a < 0 or b < 0: 
        print("A or B smaller than zero")
        return 0
    if a > N or b > N:
        print('A or B bigger then N')
        return 0
    
    if a == 0:
        a_fat = 1
    if b == 0:
        b_fat = 1
        return n_fat
    """
    
    #a_fat = factorial(int(a))
    a_fat = gamma(a + 1)
    b_fat = gamma(b + 1)
    n_fat = gamma(N + 1)
    return n_fat/(a_fat*b_fat)

def path_probability_discrete(Limit_1: int, Limit_2: int, N: int, mu_U: int, mu_D: int, ax_X0: int, U: int = -1) -> None:
    Limit_1 += 1
    Limit_2 += 1
    n1 = aleph_function_discrete(Limit_1, N, mu_U, mu_D, ax_X0)
    print("N1")
    print(n1)
    n2 = aleph_function_discrete(Limit_2, N, mu_U, mu_D, ax_X0)
    print("N2")
    print(n2)
    #n12 = aleph_function_discrete(Limit_1 - Limit_2, N, mu_U, mu_D, ax_X0)
    n0 = aleph_function_discrete(0, N, mu_U, mu_D, ax_X0)

    #if U > -1:
    #    n0 = factorial(N)/(factorial(U)*factorial(N - U))
    #n0 = factorial(int(N))/((factorial(int(U)))*(factorial(int(N - U))))
    P = (n1 + n2)/(n0)
    print("Stuff")
    print("N1")
    print(n1)
    print("N2")
    print(n2)
    #print(n12)
    print("N0")
    print(n0)
    return P