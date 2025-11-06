
import math

def main():
    GOS = 0.5/100      # 0.5% blocking
    Au = 0.1           # Traffic/user (Erlang)
    A = [0.005, 1.13, 3.96, 11.1, 80.9]  # Erlang B for 0.5% GOS
    C = [1, 5, 10, 20, 100]              # Trunked channels

    U = [round(a / Au) for a in A]       # Users supported per channel count

    print("Channels (C) : ", C)
    print("Capacity (A) : ", A)
    print("Users (U)    : ", U)

if __name__ == "__main__":
    main()
