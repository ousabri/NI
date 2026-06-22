
import numpy as np
import matplotlib.pyplot as plt


X=np.linspace(-5,5,100)
Y=np.array([x**2 for x in X])


plt.plot(X,Y, ls='dashed')
plt.show(block=False)
