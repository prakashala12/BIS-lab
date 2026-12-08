
    import numpy as np

    np.random.seed(0)

    P_demand = 300

    n_wolves = 30
    iterations = 100

    P1_min = 100
    P1_max = 200

    def fitness(P1):

        P2 = P_demand - P1

        cost1 = 1000 + 0.01 * P1**2 + 2 * P1
        cost2 = 720 + 0.015 * P2**2 + 1 * P2

        return cost1 + cost2


    wolves = np.random.uniform(
        P1_min, P1_max, (n_wolves, 1)
    )

    alpha_pos = None
    beta_pos = None
    delta_pos = None

    alpha_score = float('inf')
    beta_score = float('inf')
    delta_score = float('inf')


    for t in range(iterations):

        for i in range(n_wolves):

            wolves[i] = np.clip(
                wolves[i], P1_min, P1_max
            )

            score = fitness(wolves[i][0])

            if score < alpha_score:

                delta_score = beta_score
                delta_pos = beta_pos

                beta_score = alpha_score
                beta_pos = alpha_pos

                alpha_score = score
                alpha_pos = wolves[i].copy()

            elif score < beta_score:

                delta_score = beta_score
                delta_pos = beta_pos

                beta_score = score
                beta_pos = wolves[i].copy()

            elif score < delta_score:

                delta_score = score
                delta_pos = wolves[i].copy()

        a = 2 - 2 * t / iterations

        for i in range(n_wolves):

            r1 = np.random.rand()
            r2 = np.random.rand()

            A1 = 2 * a * r1 - a
            C1 = 2 * r2

            D_alpha = abs(C1 * alpha_pos - wolves[i])
            X1 = alpha_pos - A1 * D_alpha

            r1 = np.random.rand()
            r2 = np.random.rand()

            A2 = 2 * a * r1 - a
            C2 = 2 * r2

            D_beta = abs(C2 * beta_pos - wolves[i])
            X2 = beta_pos - A2 * D_beta

            r1 = np.random.rand()
            r2 = np.random.rand()

            A3 = 2 * a * r1 - a
            C3 = 2 * r2

            D_delta = abs(C3 * delta_pos - wolves[i])
            X3 = delta_pos - A3 * D_delta

            wolves[i] = (X1 + X2 + X3) / 3


    P1 = float(alpha_pos[0])
    P2 = P_demand - P1

    minimum_cost = fitness(P1)
    print("Nandini Mani Manuballa")
    print("1WA24CS179")

    print("========== GWO RESULTS ==========")

    print("Optimal Generator Outputs:")

    print("P1 =", round(P1, 2), "MW")
    print("P2 =", round(P2, 2), "MW")

    print("Minimum Fuel Cost =", round(minimum_cost, 1))
