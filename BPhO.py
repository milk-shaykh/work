import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(0,10)
y = np.sin(x)
plt.plot(x,np.cos(x), label = "y=cos(x)")
plt.xlabel("x")
plt.ylabel("y")
plt.show()