import numpy as np

def lmtd(t1_hot, t2_hot, t1_cold, t2_cold):
    delta_t1 = t1_hot - t2_cold
    delta_t2 = t2_hot - t1_cold
    if delta_t1 == delta_t2:
        return delta_t1
    else:
        return (delta_t1 - delta_t2) / np.log(delta_t1 / delta_t2)

