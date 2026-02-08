import numpy as np

def load_and_check():
    try:
        # LEVEL 1: Loading the matrix from my data.csv
        data = np.genfromtxt('data.csv', delimiter=',', skip_header=1)

        print("SUCCESS: DATA LOADED!")
        print(f"Matrix shape: {data.shape}")

        # Split into X(features) & y(price)
        x = data[:, :-1]
        y = data[:, -1]

        print(f"Houses found: {x.shape[0]}")
        print(f"Features found: {x.shape[1]}")
        
    except Exception as e:
      print("ERROR: File not found or name is wrong!")
      print(e)

if __name__ == "__main__":
    load_and_check()
