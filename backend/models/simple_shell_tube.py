from backend.calculations.lmtd import lmtd
from backend.calculations.ntu import effectiveness_ntu
from backend.fluids.coolprop_interface import get_props

class SimpleShellTubeHX:
    def __init__(self, hot_inlet_temp, hot_outlet_temp, cold_inlet_temp,
                 fluid_hot, fluid_cold, P_hot, P_cold, C_min, C_max, hx_type='counterflow'):
        self.Th_in = hot_inlet_temp
        self.Th_out = hot_outlet_temp
        self.Tc_in = cold_inlet_temp
        self.fluid_hot = fluid_hot
        self.fluid_cold = fluid_cold
        self.P_hot = P_hot
        self.P_cold = P_cold
        self.C_min = C_min
        self.C_max = C_max
        self.hx_type = hx_type

    def calculate_LMTD(self):
        return lmtd(self.Th_in, self.Th_out, self.Tc_in, self.Tc_in + (self.Th_in - self.Th_out))

    def calculate_effectiveness(self, ntu):
        cr = self.C_min / self.C_max
        return effectiveness_ntu(cr, ntu, self.hx_type)

    def get_fluid_props(self):
        props_hot = get_props(self.fluid_hot, (self.Th_in + self.Th_out) / 2, self.P_hot)
        props_cold = get_props(self.fluid_cold, self.Tc_in, self.P_cold)
        return props_hot, props_cold

