SUFFIXES = ['K', 'M', 'B', 'T', 'Qa', 'Qi', 'Sx', 'Sp', 'Oc', 'No']


def format_number(n):
    n = float(n)
    if n < 0:
        return f"-{format_number(-n)}"
    if n < 1000:
        return str(int(n)) if n == int(n) else f"{n:.1f}"
    mag = 0
    while n >= 999.995 and mag < len(SUFFIXES) - 1:
        n /= 1000.0
        mag += 1
    return f"{n:.2f}{SUFFIXES[mag - 1]}"
