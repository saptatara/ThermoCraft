import CoolProp.CoolProp as CP

def get_props(fluid, T, P):
    """ Returns dict of key properties """
    props = {}
    props['density'] = CP.PropsSI('D', 'T', T, 'P', P, fluid)
    props['cp'] = CP.PropsSI('C', 'T', T, 'P', P, fluid)
    props['viscosity'] = CP.PropsSI('V', 'T', T, 'P', P, fluid)
    props['conductivity'] = CP.PropsSI('L', 'T', T, 'P', P, fluid)
    return props

