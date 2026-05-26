import React, { useState } from 'react';

const Entrenamiento = () => {
  const [frase, setFrase] = useState('');
  const [accion, setAccion] = useState('abrir_aplicacion');
  const [valor, setValor] = useState('');

  const guardarEntrenamiento = async () => {
    const entrada = { frase, accion, valor };

    const res = await fetch('http://localhost:5000/entrenar', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(entrada),
    });

    const data = await res.json();
    alert(data.mensaje);
  };

  return (
    <div className="entrenamiento">
      <h2>Entrenar asistente</h2>
      <input
        type="text"
        placeholder="Frase de activación"
        value={frase}
        onChange={(e) => setFrase(e.target.value)}
      />
      <select value={accion} onChange={(e) => setAccion(e.target.value)}>
        <option value="abrir_aplicacion">Abrir aplicación</option>
        <option value="respuesta_logica">Respuesta lógica</option>
      </select>
      <input
        type="text"
        placeholder="Valor (app o respuesta)"
        value={valor}
        onChange={(e) => setValor(e.target.value)}
      />
      <button onClick={guardarEntrenamiento}>Guardar</button>
    </div>
  );
};

export default Entrenamiento;
