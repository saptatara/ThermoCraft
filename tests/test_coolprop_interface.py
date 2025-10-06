from backend.fluids.coolprop_interface import get_props
import CoolProp.CoolProp as CP

def print_available_fluids():
    try:
        fluids_str = CP.get_global_param_string("fluids_list")
        print("Supported fluids in CoolProp:")
        for f in fluids_str.split(','):
            print(f)
    except Exception as e:
        print("Error retrieving fluid list:", e)

def test_water_props():
    # Query saturated liquid properties at 373.15 K (100°C)
    props = get_props('Water', 373.15, 101325, phase='liquid')
    print("Density (liquid) returned:", props['density'])
    assert props['density'] > 900, "Density test failed"

if __name__ == "__main__":
    print_available_fluids()
    test_water_props()
    print("CoolProp water properties test passed.")

