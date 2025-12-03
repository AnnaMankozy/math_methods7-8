import math

# Функція (твоя)
def f(x, y):
    return x**3 + y**3 - 3*x*y

# Форматований вивід
def fmt(v):
    return str(round(v, 6))

# Стандартне відхилення
def simplex_std(values):
    mean = sum(values) / len(values)
    return math.sqrt(sum((v - mean)**2 for v in values) / len(values))


def nelder_mead_no_expansion():

    # Початкова точка
    x_start = 3
    y_start = 3

    # Параметри з твого документа
    h1 = 0.5176
    h2 = 1.9318

    alpha = 1     # reflection
    beta = 0.5    # contraction
    epsilon = 0.05

    # Початковий симплекс
    x0 = [x_start, y_start]
    x1 = [x_start + h1, y_start + h2]
    x2 = [x_start + h2, y_start + h1]

    simplex = [x0, x1, x2]

    print("ПОЧАТКОВИЙ СИМПЛЕКС:")
    for i, p in enumerate(simplex):
        print(f"x({i}) = ({fmt(p[0])}, {fmt(p[1])}),  f = {fmt(f(*p))}")
    print()

    iteration = 1

    while True:

        print(f"\n------------- ІТЕРАЦІЯ {iteration} -------------")

        # Сортування точок: найкраща → найгірша
        simplex.sort(key=lambda p: f(*p))
        xl, xg, xh = simplex

        fl = f(*xl)
        fg = f(*xg)
        fh = f(*xh)

        print(f"xl = {xl}, f = {fmt(fl)}")
        print(f"xg = {xg}, f = {fmt(fg)}")
        print(f"xh = {xh}, f = {fmt(fh)}")

        # Центр тяжіння без xh
        x0 = [(xl[0] + xg[0]) / 2, (xl[1] + xg[1]) / 2]
        print(f"Центр тяжіння x0 = ({fmt(x0[0])}, {fmt(x0[1])})")

        # Відбиття (reflection)
        xr = [
            x0[0] + alpha * (x0[0] - xh[0]),
            x0[1] + alpha * (x0[1] - xh[1])
        ]
        fr = f(*xr)

        print(f"xr = {xr}, fr = {fmt(fr)}")

        # 🔥 ЛОГІКА ЯК У ТВОЄМУ ДОКУМЕНТІ (без γ-розтягнення!)
        if fl <= fr < fg:
            print("Відбиття успішне → замінюємо xh → xr")
            simplex[2] = xr

        else:
            print("Відбиття неуспішне → стискання")

            # Стискання (contraction)
            xc = [
                x0[0] + beta * (xh[0] - x0[0]),
                x0[1] + beta * (xh[1] - x0[1])
            ]

            fc = f(*xc)
            print(f"xc = {xc}, fc = {fmt(fc)}")

            if fc < fh:
                print("Стискання успішне → замінюємо xh → xc")
                simplex[2] = xc

            else:
                print("Стискання неуспішне → повне стискання симплекса")
                # shrink (повне стискання)
                simplex[1] = [
                    xl[0] + 0.5 * (xg[0] - xl[0]),
                    xl[1] + 0.5 * (xg[1] - xl[1])
                ]
                simplex[2] = [
                    xl[0] + 0.5 * (xh[0] - xl[0]),
                    xl[1] + 0.5 * (xh[1] - xl[1])
                ]

        # Перевірка збіжності
        values = [f(*p) for p in simplex]
        curr_std = simplex_std(values)
        print(f"СКО = {fmt(curr_std)}")

        if curr_std < epsilon:
            print("\nЗБІЖНІСТЬ ДОСЯГНУТА!")
            simplex.sort(key=lambda p: f(*p))
            print(f"Мінімум у точці: {simplex[0]}")
            print(f"f_min = {fmt(f(*simplex[0]))}")
            return simplex[0]

        iteration += 1



# Запуск
nelder_mead_no_expansion()

