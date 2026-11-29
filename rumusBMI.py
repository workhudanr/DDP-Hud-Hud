def BMI(BB, TB):
    if TB <= 0:
        return None
    else:
        Hitung = BB / (TB ** 2)
        return Hitung