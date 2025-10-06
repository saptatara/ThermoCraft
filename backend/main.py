from calculations.lmtd import lmtd
from calculations.ntu import effectiveness_ntu
from fluids.coolprop_interface import get_props

print("LMTD Example:", lmtd(90, 70, 30, 50))
print("Effectiveness-NTU Example:", effectiveness_ntu(0.5, 2.0))
print("CoolProp Water Example:", get_props('Water', 350, 101325))

