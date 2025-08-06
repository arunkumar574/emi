// App.js
import React, { useState } from 'react';

function EMICalculator() {
  const [principal, setPrincipal] = useState('');
  const [rate, setRate] = useState('');
  const [tenure, setTenure] = useState('');
  const [emi, setEmi] = useState(null);

  const calculateEMI = () => {
    const P = parseFloat(principal);
    const R = parseFloat(rate) / (12 * 100); // monthly interest
    const N = parseFloat(tenure) * 12; // months

    if (!P || !R || !N) {
      setEmi('Invalid input');
      return;
    }

    const emiCalc =
      (P * R * Math.pow(1 + R, N)) /
      (Math.pow(1 + R, N) - 1);

    setEmi(emiCalc.toFixed(2));
  };

  return (
    <div style={{ maxWidth: 400, margin: 'auto', padding: 20, textAlign: 'center', border: '1px solid #ccc', borderRadius: 10 }}>
      <h2>EMI Calculator</h2>
      <input
        type="number"
        placeholder="Loan Amount (₹)"
        value={principal}
        onChange={(e) => setPrincipal(e.target.value)}
        style={{ padding: 10, width: '100%', marginBottom: 10 }}
      />
      <input
        type="number"
        placeholder="Annual Interest Rate (%)"
        value={rate}
        onChange={(e) => setRate(e.target.value)}
        style={{ padding: 10, width: '100%', marginBottom: 10 }}
      />
      <input
        type="number"
        placeholder="Tenure (Years)"
        value={tenure}
        onChange={(e) => setTenure(e.target.value)}
        style={{ padding: 10, width: '100%', marginBottom: 10 }}
      />
      <button onClick={calculateEMI} style={{ padding: 10, width: '100%', backgroundColor: '#4CAF50', color: 'white' }}>
        Calculate EMI
      </button>
      {emi && (
        <div style={{ marginTop: 20 }}>
          <h3>Monthly EMI: ₹{emi}</h3>
        </div>
      )}
    </div>
  );
}

export default EMICalculator;
