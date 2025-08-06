import matplotlib.pyplot as plt
import numpy as np
equation = int(input("Choose the equation, 1.Linear(Ax+b), 2.Quadratic(Ax^2 + Bx + C) 3.Cubic(Ax^3 + Bx^2 + Cx + D)"))

if equation == 1:
    a = float(input("Choose your a value: "))
    b = float(input("Choose your b value: "))
    x = np.linspace(0,50,100)
    y = a*x + b
elif equation == 2:
    a = float(input("Choose your a value: "))
    b = float(input("Choose your b value: "))
    c = float(input("Choose your C value: "))
    x = np.linspace(0,50,100)
    y = a*x**2 + b*x + c
elif equation == 3:
    a = float(input("Choose your a value: "))
    b = float(input("Choose your b value: "))
    c = float(input("Choose your C value: "))
    d = float(input("Choose your D value: "))
    x = np.linspace(0,50,100)
    y = a*x**3 + b*x**2 + c*x + d

plt.plot(x,y,"r--",label="y = x",linewidth = "4")
plt.legend()
plt.title("equation chooser")
plt.show()