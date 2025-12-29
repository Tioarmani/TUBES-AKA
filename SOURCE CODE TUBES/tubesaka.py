import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# --- Parameter yang dapat diubah --- #
start_songs = 100
end_songs = 10000
step_songs = 50

iterative_linear_coeff = 0.1
iterative_noise_std = 0.5

recursive_linear_coeff = 0.15
recursive_log_coeff = 2
recursive_noise_std = 1

display_rows_limit = 5 # Jumlah baris data yang ditampilkan
# ---------------------------------- #

# Generate dummy data
np.random.seed(42)
num_songs = np.arange(start_songs, end_songs + 1, step_songs)

# Simulate iterative time (linear growth with some noise)
iterative_time = num_songs * iterative_linear_coeff + np.random.normal(0, iterative_noise_std, len(num_songs))
iterative_time = np.maximum(0.1, iterative_time) # Ensure non-negative times

# Simulate recursive time (slightly faster growth for larger numbers, simulating overhead)
recursive_time = num_songs * recursive_linear_coeff + np.log(num_songs) * recursive_log_coeff + np.random.normal(0, recursive_noise_std, len(num_songs))
recursive_time = np.maximum(0.1, recursive_time) # Ensure non-negative times

data = {
    'Jumlah Lagu': num_songs,
    'Waktu Iteratif (ms)': iterative_time,
    'Waktu Rekursif (ms)': recursive_time
}
df = pd.DataFrame(data)

print("Data Dummy Perbandingan Algoritma:")
display(df.head(display_rows_limit))