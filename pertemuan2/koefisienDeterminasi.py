# from sklearn.metrics import r2_score

# r2 = r2_score(Y, Y_pred)
# print(f"R² Score: {r2:.2f}")



from sklearn.metrics import r2_score

# Data asli
Y = [3, 5, 7, 9]

# Hasil prediksi model
Y_pred = [2.8, 5.1, 6.9, 9.2]

r2 = r2_score(Y, Y_pred)
print(f"R² Score: {r2:.2f}")