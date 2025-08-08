import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [selectedFile, setSelectedFile] = useState(null);
  const [result, setResult] = useState('');
  const [loading, setLoading] = useState(false);

  const handleFileChange = (e) => {
    setSelectedFile(e.target.files[0]);
    setResult('');
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    if (!selectedFile) {
      alert('Please upload a QR code image.');
      return;
    }

    const formData = new FormData();
    formData.append('qr', selectedFile);

    setLoading(true);
    try {
      const response = await axios.post('http://localhost:5000/scan', formData);
      setResult(response.data.message);
    } catch (error) {
      setResult('Error: Could not analyze the QR code.');
    }
    setLoading(false);
  };

  return (
    <div className="App">
      <h1>UPI QR Code Fraud Detection</h1>
      <form onSubmit={handleSubmit}>
        <input type="file" accept="image/*" onChange={handleFileChange} />
        <button type="submit">Scan QR</button>
      </form>

      {loading && <p>Analyzing...</p>}
      {result && <p><strong>Result:</strong> {result}</p>}
    </div>
  );
}

export default App;
