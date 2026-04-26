import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# Voltage (V)
V = np.array([0.107,0.204,0.273,0.313,0.346,0.371,0.388,0.405,0.420,0.431])

# Current (I)
I = np.array([0.002,0.0008,0.070,0.177,0.320,0.479,0.64,0.808,0.997,1.170])

V_T = 0.02586  # termal volt

# diode model 
def diode_model(V, I_S, n):
    return I_S * (np.exp(V / (n * V_T)) - 1)

# initial guess
p0 = [1e-9, 1.9]

# fit
params, cov = curve_fit(diode_model, V, I, p0=p0)
I_S_fit, n_fit = params

print("I_S =", I_S_fit)
print("n =", n_fit)

# fit eğrisi için değerler
V_fit = np.linspace(-0.2, max(V), 200)
I_fit = diode_model(V_fit, I_S_fit, n_fit)

# bias point
V_bias = 0.3
I_bias = diode_model(V_bias, I_S_fit, n_fit)

# plot
plt.scatter(V, I, label="Data")
plt.plot(V_fit, I_fit, 'r', label="Fit")

# bias point gösterme
plt.scatter(V_bias, I_bias, color='red', s=100)
plt.annotate("Bias Point (0.3V)",
             (V_bias, I_bias),
             textcoords="offset points",
             xytext=(10,10))

plt.xlabel("V (V)")
plt.ylabel("I (mA)")


ax = plt.gca()
ax.spines['left'].set_position(('data', 0))
ax.spines['bottom'].set_position(('data', 0))



plt.grid()
plt.legend()
plt.show()