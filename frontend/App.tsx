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
    } catch (error) {
      setResult('Error calling API: ' + error.message);
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h1>Heat Exchanger Calculator</h1>
      <div>
        <label>Hot Inlet Temp (K): </label>
        <input value={hotIn} onChange={e => setHotIn(e.target.value)} />
      </div>
      <div>
        <label>Hot Outlet Temp (K): </label>
        <input value={hotOut} onChange={e => setHotOut(e.target.value)} />
      </div>
      <div>
        <label>Cold Inlet Temp (K): </label>
        <input value={coldIn} onChange={e => setColdIn(e.target.value)} />
      </div>
      <button onClick={handleCalculate}>Calculate</button>
      <pre style={{ whiteSpace: 'pre-wrap', marginTop: 20 }}>{result}</pre>
    </div>
  );
}

export default App;

