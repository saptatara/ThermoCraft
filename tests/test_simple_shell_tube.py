from backend.models.simple_shell_tube import SimpleShellTubeHX

def test_simple_shell_tube():
    # Create instance with sample data
    hx = SimpleShellTubeHX(
        hot_inlet_temp=370,      # K
        hot_outlet_temp=350,     # K
        cold_inlet_temp=300,     # K
        fluid_hot='Water',
        fluid_cold='Water',
        P_hot=101325,            # Pa
        P_cold=101325,           # Pa
        C_min=1000,              # Min heat capacity rate (W/K)
        C_max=2000               # Max heat capacity rate (W/K)
    )
    
    lmtd = hx.calculate_LMTD()
    ntu = 1.5
    effectiveness = hx.calculate_effectiveness(ntu)
    props_hot, props_cold = hx.get_fluid_props()

    print(f"LMTD: {lmtd:.2f} K")
    print(f"Effectiveness: {effectiveness:.3f}")
    print(f"Hot fluid density: {props_hot['density']:.1f} kg/m³")
    print(f"Cold fluid density: {props_cold['density']:.1f} kg/m³")

    assert lmtd > 0, "LMTD must be positive."
    assert 0 < effectiveness <= 1, "Effectiveness must be between 0 and 1."

if __name__ == "__main__":
    test_simple_shell_tube()

