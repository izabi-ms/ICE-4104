
import math

def main():
    pt = 50; fc = 900; gt = 1; gr = 1; d = 100; L = 1
    # Note: This mirrors the original expression exactly.
    lam = (3*10e8)/(fc*10e6)   # As in MATLAB snippet (3e9 / 9e8 = 3.33 m)

    # (a) dBm, (b) dBW
    tr_dBm = math.ceil(10*math.log10(pt*1000))
    tr_dBW = math.ceil(10*math.log10(pt))

    # (c) Received power at 100 m (Friis)
    c = ((pt*gt*gr*(lam**2))/(((4*3.1416)**2)*(d**2)*L))*1000
    Pr = 10*math.log10(c)

    # (d) Scale to 10 km (free-space 1/d^2 law in dB)
    d2 = Pr + (20*math.log10(100/10000))

    print(f"Transmit power: {tr_dBm} dBm, {tr_dBW} dBW")
    print(f"Rx power at 100 m: {Pr:.2f} dBm")
    print(f"Rx power at 10 km: {d2:.2f} dBm")

if __name__ == "__main__":
    main()
