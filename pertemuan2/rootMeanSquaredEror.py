# rmse = np.sqrt(mse)
# print(f"RMSE: {rmse:.2f}")

import numpy as np
from sklearn.metrics import mean_squared_error

# Data aktual
Y = np.array([300, 420, 500, 600, 750])

# Data prediksi
Y_pred = np.array([320, 410, 490, 610, 740])

# Hitung MSE
mse = mean_squared_error(Y, Y_pred)

# Hitung RMSE
rmse = np.sqrt(mse)

print(f"MSE: {mse:.2f}")
print(f"RMSE: {rmse:.2f}")