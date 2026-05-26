import React, { useState } from 'react';
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom';
import Menu from './components/Menu';
import Entrenamiento from './components/Entrenamiento';
import './styles/App.css';

function Principal() {
  const [input, setInput] = useState('');
  const [respuesta, setRespuesta] = useState('');
  const [menuAbierto, setMenuAbierto] = useState(false);

  const enviarComando = async () => {
    const res = await fetch('http://localhost:5000/comando', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ comando: input }),
    });
    const data = await res.json();
    setRespuesta(data.respuesta);
  };

  return (
    <div className="App">
      <Menu abierto={menuAbierto} setAbierto={setMenuAbierto} />
      <h1>Asistente Virtual</h1>
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Escribe un comando"
      />
      <button onClick={enviarComando}>Enviar</button>
      <p><strong>Respuesta:</strong> {respuesta}</p>
    </div>
  );
}

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/" element={<Principal />} />
        <Route path="/entrenamiento" element={<Entrenamiento />} />
      </Routes>
    </Router>
  );
}

export default App;
