import CoolProp.CoolProp as CP

def get_props(fluid, T, P, phase='any'):
    """
    Returns a dictionary of key fluid properties at temperature T (K) and pressure P (Pa).
    phase: 'any' (default) uses P, 
           'liquid' specifies saturated liquid phase at T using quality Q=0,
           'vapor' specifies saturated vapor phase at T using quality Q=1.
    """
    if phase == 'liquid':
        Q = 0  # saturated liquid quality
        density = CP.PropsSI('D', 'T', T, 'Q', Q, fluid)
        cp = CP.PropsSI('C', 'T', T, 'Q', Q, fluid)
        viscosity = CP.PropsSI('V', 'T', T, 'Q', Q, fluid)
        conductivity = CP.PropsSI('L', 'T', T, 'Q', Q, fluid)
    elif phase == 'vapor':
        Q = 1  # saturated vapor quality
        density = CP.PropsSI('D', 'T', T, 'Q', Q, fluid)
        cp = CP.PropsSI('C', 'T', T, 'Q', Q, fluid)
        viscosity = CP.PropsSI('V', 'T', T, 'Q', Q, fluid)
        conductivity = CP.PropsSI('L', 'T', T, 'Q', Q, fluid)
    else:
        density = CP.PropsSI('D', 'T', T, 'P', P, fluid)
        cp = CP.PropsSI('C', 'T', T, 'P', P, fluid)
        viscosity = CP.PropsSI('V', 'T', T, 'P', P, fluid)
        conductivity = CP.PropsSI('L', 'T', T, 'P', P, fluid)

    return {
        'density': density,
        'cp': cp,
        'viscosity': viscosity,
        'conductivity': conductivity,
    }

