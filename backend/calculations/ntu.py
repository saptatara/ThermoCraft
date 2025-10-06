import numpy as np

def effectiveness_ntu(cr, ntu, hx_type='counterflow'):
    """
    Calculate heat exchanger effectiveness using NTU method.
    
    Parameters:
    - cr: heat capacity rate ratio (C_min / C_max), 0 <= cr <= 1
    - ntu: number of transfer units
    - hx_type: type of exchanger ('counterflow' supported)
    
    Returns:
    - effectiveness (0 <= eff <= 1)
    """
    if hx_type == 'counterflow':
        if cr == 1:
            # Simplified formula for cr = 1
            effectiveness = ntu / (1 + ntu)
        else:
            effectiveness = (1 - np.exp(-ntu * (1 - cr))) / (1 - cr * np.exp(-ntu * (1 - cr)))
        return effectiveness
    else:
        raise NotImplementedError("Only 'counterflow' heat exchanger type is supported in this version.")

