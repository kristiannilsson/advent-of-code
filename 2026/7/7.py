from z3 import Real, Solver, sat


with open("7.txt") as f:
    lines = f.read().splitlines()


s = Solver()
for line in lines:
    parts = line.split()
    if parts[2] == "at":
        y, x = parts[3].split(",")
        s.add(Real(f"{parts[0]}_y") == int(y))
        s.add(Real(f"{parts[0]}_x") == int(x))
    elif parts[3] == "from":
        dy, dx = parts[2].split(",")
        s.add(Real(f"{parts[0]}_y") == Real(f"{parts[4]}_y") + int(dy))
        s.add(Real(f"{parts[0]}_x") == Real(f"{parts[4]}_x") + int(dx))
    else:
        s.add((Real(f"{parts[3]}_y") + Real(f"{parts[5]}_y")) == Real(f"{parts[0]}_y") * 2)
        s.add((Real(f"{parts[3]}_x") + Real(f"{parts[5]}_x")) == Real(f"{parts[0]}_x") * 2)

if s.check() == sat:
    m = s.model()
    print(m[Real("SHOVEL_y")], m[Real("SHOVEL_x")])
    print(m[Real("X_y")], m[Real("X_x")])