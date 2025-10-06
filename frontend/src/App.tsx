import React, { useState } from 'react';
import axios from 'axios';

function App() {
  const [hotIn, setHotIn] = useState('370');
  const [hotOut, setHotOut] = useState('350');
  const [coldIn, setColdIn] = useState('300');
  const [result, setResult] = useState('');

  const handleCalculate = async () => {
    try {
      const response = await axios.post('http://localhost:5000/calculate', {
        Th_in: parseFloat(hotIn),
        Th_out: parseFloat(hotOut),
        Tc_in: parseFloat(coldIn),
        C_min: 1000,
        C_max: 2000,
        ntu: 1.5
      });
      setResult(`LMTD: ${response.data.lmtd.toFixed(2)} K\nEffectiveness: ${response.data.effectiveness.toFixed(3)}`);
    } catch (error: any) {
      setResult('Error calling API: ' + (error.response?.data?.error || error.message));
    }
  };

  return (
    <div style={{ padding: 20, maxWidth: 400, margin: 'auto' }}>
      <h1>Heat Exchanger Calculator</h1>

      <label>Hot Inlet Temp (K):</label><br />
      <input
        type="number"
        value={hotIn}
        onChange={e => setHotIn(e.target.value)}
        style={{ width: '100%', marginBottom: 10 }}
      />

      <label>Hot Outlet Temp (K):</label><br />
      <input
        type="number"
        value={hotOut}
        onChange={e => setHotOut(e.target.value)}
        style={{ width: '100%', marginBottom: 10 }}
      />

      <label>Cold Inlet Temp (K):</label><br />
      <input
        type="number"
        value={coldIn}
        onChange={e => setColdIn(e.target.value)}
        style={{ width: '100%', marginBottom: 10 }}
      />

      <button onClick={handleCalculate} style={{ width: '100%', padding: 10, fontWeight: 'bold' }}>
        Calculate
      </button>

      <pre style={{ whiteSpace: 'pre-wrap', marginTop: 20, backgroundColor: '#f4f4f4', padding: 10, borderRadius: 4 }}>
        {result}
      </pre>
    </div>
  );
}

export default App;

