import math

def f(x, y):
    return x**3 + y**3 - 3*x*y

def fmt(v):
    return str(round(v, 4))

def simplex_std(values):
    mean = sum(values) / len(values)
    return math.sqrt(sum((v - mean)**2 for v in values) / len(values))

def round4(p):
    return [round(p[0], 4), round(p[1], 4)]

def nelder_mead_no_expansion():

    x_start = 3
    y_start = 3

    h1 = 0.5176 
    h2 = 1.9318

    alpha = 1     
    beta = 0.5 
    epsilon = 0.01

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
        print(f"\n ІТЕРАЦІЯ {iteration}")

        simplex.sort(key=lambda p: f(*p)) # Сортуємо симплекс за значенням функції
        xl, xg, xh = simplex

        fl = round(f(*xl), 4)
        fg = round(f(*xg), 4)
        fh = round(f(*xh), 4)

        print(f"xl = {xl}, f = {fmt(fl)}")
        print(f"xg = {xg}, f = {fmt(fg)}")
        print(f"xh = {xh}, f = {fmt(fh)}")

        x0_center = round4([(xl[0] + xg[0]) / 2, (xl[1] + xg[1]) / 2]) # Центр тяжіння без xh
        print(f"Центр тяжіння x0 = ({fmt(x0_center[0])}, {fmt(x0_center[1])})")

        xr = round4([x0_center[0] + alpha * (x0_center[0] - xh[0]),  # Відбиття
                     x0_center[1] + alpha * (x0_center[1] - xh[1])])
        fr = round(f(*xr), 4)
        print(f"xr = ({fmt(xr[0])}, {fmt(xr[1])}), fr = {fmt(fr)}")

        if fl <= fr < fg:
            print("Відбиття успішне => замінюємо xh => xr")
            simplex[2] = xr
        else:
            print("Відбиття неуспішне => стискання")

            xc = round4([x0_center[0] + beta * (xh[0] - x0_center[0]),  # Стискання
                         x0_center[1] + beta * (xh[1] - x0_center[1])])
            fc = round(f(*xc), 4)
            print(f"xc = ({fmt(xc[0])}, {fmt(xc[1])}), fc = {fmt(fc)}")

            if fc < fh:
                print("Стискання успішне => замінюємо xh => xc")
                simplex[2] = xc
            else:
                print("Стискання неуспішне => повне стискання симплекса")
                simplex[1] = round4([xl[0] + 0.5 * (xg[0] - xl[0]),
                                     xl[1] + 0.5 * (xg[1] - xl[1])])
                simplex[2] = round4([xl[0] + 0.5 * (xh[0] - xl[0]),
                                     xl[1] + 0.5 * (xh[1] - xl[1])])

        values = [round(f(*p), 4) for p in simplex] # Оновлюємо значення функції після ВСІХ змін симплекса

        curr_std = round(simplex_std(values), 4) # Перевірка збіжності
        print(f"σ = {curr_std}")

        if curr_std < epsilon:
            print("\nЗБІЖНІСТЬ ДОСЯГНУТА!")
            xmin = simplex[2] # Мінімум беремо саме останню точку, що замінила xh
            fmin = round(f(*xmin), 4)
            print(f"Мінімум у точці: {xmin}")
            print(f"f_min = {fmin}")
            return xmin

        iteration += 1

nelder_mead_no_expansion()

