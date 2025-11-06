
import math

def main():
    f = 900; g = 2.55               # MHz, dB
    gain = (10**(g/10))             # Linear gain
    lemda = (3*(10**8))/(f*(10**6))
    L = lemda/4                     # Antenna length (m)

    # Two-ray parameters
    d = 5000; E0 = 10**-3; d0 = 1000; ht = 50; hr = 1.5
    Er_d = (2*E0*d0*2*3.1416*ht*hr)/(lemda*(d**2))  # Approx. 2-ray E-field
    Ae = (gain*(lemda**2))/(4*3.1416)               # Effective aperture
    Pr_d = ((Er_d**2)/(120*3.1416))*Ae              # Received power (W)
    Pr_dB = 10*math.log10(Pr_d)

    print(f"Quarter-wave monopole length L = {L:.4f} m")
    print(f"Two-ray received power = {Pr_d:.6e} W ({Pr_dB:.2f} dBW)")

if __name__ == "__main__":
    main()
