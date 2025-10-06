import numpy as np

def effectiveness_ntu(cr, ntu, hx_type='counterflow'):
    if hx_type == 'counterflow':
        return (1 - np.exp(-ntu * (1 - cr))) / (1 - cr * np.exp(-ntu * (1 - cr)))
    else:
        raise NotImplementedError('Only counterflow NTU implemented.')

