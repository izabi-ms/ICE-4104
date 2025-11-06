
import math

def main():
    R = 1.387; n = 4; N = 60
    area = round(2.5981*(R**2))  # km^2 per cell (rounded)
    C = N/4                      # Channels per cell (15)
    A = 9                        # Erlang/cell @ C=15, P(delay)>0 = 5% (chart)

    # (a) Users per km^2 at Au=0.029 Erlang/user
    Au = 0.029
    U = math.floor(A/Au)
    U_per = round(U/area)

    # (b) Conditional delay > 10 s (Erlang C tail)
    lamda = 1
    H = (Au/lamda)*3600  # Holding time (s)
    Prb = math.exp((-(C - A)*10)/H)  # P(delay>10 s | delayed)

    # (c) Unconditional P(delay>10 s)
    Prc = 0.05 * Prb * 100

    print(f"Users per km^2: {U_per}")
    print(f"P(delay > 10 s | delayed): {Prb:.6f}")
    print(f"P(delay > 10 s): {Prc:.4f}%")

if __name__ == "__main__":
    main()
