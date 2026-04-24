# NumPy Speed Test
# Assignment Date: 20/02/2026

import time
import numpy as np

# Test with Python list
python_list = list(range(1_000_000))

start_time = time.time()
python_result = [x * 2 for x in python_list]   # simple operation
end_time = time.time()
python_time = end_time - start_time

# Test with NumPy array
numpy_array = np.arange(1_000_000)

start_time = time.time()
numpy_result = numpy_array * 2   # vectorized operation
end_time = time.time()
numpy_time = end_time - start_time

# Print results
print("Execution Time (Python List):", python_time, "seconds")
print("Execution Time (NumPy Array):", numpy_time, "seconds")
