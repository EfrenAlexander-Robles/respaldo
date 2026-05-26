import React from 'react';

const Menu = ({ abierto, setAbierto }) => {
  const toggleMenu = () => setAbierto(!abierto);

  return (
    <div className={`menu ${abierto ? 'abierto' : ''}`}>
      <button onClick={toggleMenu}>☰ Menú</button>
      {abierto && (
        <ul className="menu-opciones">
          <li onClick={() => window.location.href = "/"}>Inicio</li>
          <li onClick={() => window.location.href = "/entrenamiento"}>Entrenar asistente</li>
          <li>Colocar etiquetas</li>
          <li>Editar interfaz</li>
          <li>Activar asistente virtual</li>
          <li>Activar diagnósticos</li>
          <li>Historial</li>
          <li>Notificaciones</li>
          <li>Configuración</li>
        </ul>
      )}
    </div>
  );
};

export default Menu;
