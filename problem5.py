
import math

def main():
    total_city_coverage_area = 1300
    radius = 4
    a = (2.591*(radius**2))          # Hex cell area approx (mi^2)
    Nc = round(total_city_coverage_area/a)   # # of cells

    allocated_spectrum = 40000    # kHz (40 MHz)
    channel_width = 60            # kHz (full duplex)
    N = 7                         # Reuse
    C = round(allocated_spectrum/(channel_width*N))   # ch/cell

    A = 84                        # Erlang/cell @ C=95, GOS=2% (from chart)
    max_c_t = math.floor(Nc*A)    # Total carried traffic

    U = round(max_c_t/0.03)       # Users @ 0.03 Erlang/user

    no_of_channel = math.floor(allocated_spectrum/channel_width)
    no_of_m_p_c = math.floor(U/no_of_channel)     # Mobiles per channel

    g = C * Nc  # Theoretical max simultaneous users (all channels busy)

    print(f"Cells (Nc): {Nc}")
    print(f"Channels per cell (C): {C}")
    print(f"Total carried traffic (Erlangs): {max_c_t}")
    print(f"Users supported (U): {U}")
    print(f"Mobiles per channel: {no_of_m_p_c}")
    print(f"Theoretical max simultaneous users: {g}")

if __name__ == "__main__":
    main()
