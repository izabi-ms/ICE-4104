
import math, ast

def main():
    try:
        pl_exponent = ast.literal_eval(input('Enter Path Loss exponent with [ ] around Them : '))
    except Exception:
        print("Invalid input. Example: [4, 3]")
        return

    r_si = 15  # Required S/I (dB)
    i0 = 6     # First-tier cochannel interferers

    for n in pl_exponent:
        N = 7
        Q = math.sqrt(3*N)
        si = 10*(math.log10((Q**n)/i0))
        if si < r_si:
            i = 2; j = 2
            N = (i*i) + (i*j) + (j*j)  # 12
            Q = math.sqrt(3*N)
            si = 10*(math.log10((Q**n)/i0))
        print(f'For n = {n}: S/I={si:7.3f} dB, N={N}, Q={Q:7.3f}')

if __name__ == "__main__":
    main()
