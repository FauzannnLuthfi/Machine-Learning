import numpy as np
from sklearn.metrics import mean_squared_error

# Data aktual (Y) dan prediksi (Y_pred)
Y = np.array([300, 420, 500, 600, 750])
Y_pred = model.predict(x) # misal: [320, 410, 490, 610, 740]

# hitung MSE 
mse = mean_squared_error(Y, Y_pred)
print(f"MSE: {mse:.2f}")


# import numpy as np
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_squared_error

# # Data fitur
# X = np.array([[50], [70], [90], [110], [130]])

# # Target
# Y = np.array([300, 420, 500, 600, 750])

# # Buat & latih model
# model = LinearRegression()
# model.fit(X, Y)

# # Prediksi
# Y_pred = model.predict(X)

# # Hitung MSE
# mse = mean_squared_error(Y, Y_pred)
# print(f"MSE: {mse:.2f}")
