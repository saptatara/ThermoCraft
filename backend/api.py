from flask import Flask, request, jsonify
from flask_cors import CORS
from backend.models.simple_shell_tube import SimpleShellTubeHX

app = Flask(__name__)
CORS(app)  
@app.route('/')
def home():
    return "ThermoCraft backend is running."

@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()
    try:
        Th_in = float(data['Th_in'])
        Th_out = float(data['Th_out'])
        Tc_in = float(data['Tc_in'])
        C_min = float(data['C_min'])
        C_max = float(data['C_max'])
        ntu = float(data.get('ntu', 1.5))

        hx = SimpleShellTubeHX(
            hot_inlet_temp=Th_in,
            hot_outlet_temp=Th_out,
            cold_inlet_temp=Tc_in,
            fluid_hot='Water',
            fluid_cold='Water',
            P_hot=101325,
            P_cold=101325,
            C_min=C_min,
            C_max=C_max
        )

        lmtd = hx.calculate_LMTD()
        effectiveness = hx.calculate_effectiveness(ntu)

        return jsonify({
            'lmtd': lmtd,
            'effectiveness': effectiveness
        })

    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == "__main__":
    app.run(debug=True)

