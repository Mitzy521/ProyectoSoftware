import './App.css'
import React, { useState } from 'react';
import { useQuery, useMutation, gql } from '@apollo/client';

const GET_USERS = gql`
  query GetUsers {
    users {
      id
      name
      area
      tickets {
        id
        titulo
        estado
      }
    }
  }
`;

const CREATE_USER = gql`
  mutation CreateUser($data: UserInput!) {
    createUser(data: $data) {
      id
      name
    }
  }
`;

const CREATE_TICKET = gql`
  mutation CreateTicket($data: TicketInput!) {
    createTicket(data: $data) {
      id
      titulo
    }
  }
`;

function App() {
  const [form, setForm] = useState({ id: '', name: '', email: '', puesto: '', area: '', antiguedad: '' });
  const [ticketForm, setTicketForm] = useState({ titulo: '', descripcion: '', categoria: '', prioridad: '', pedido_id: '', cliente_id: '' });

  const { loading, data, refetch } = useQuery(GET_USERS);
  const [createUser] = useMutation(CREATE_USER);
  const [createTicket] = useMutation(CREATE_TICKET);

  // Función para Usuarios
  const handleSubmit = async (e) => {
    e.preventDefault();
    try {
      await createUser({ 
        variables: { 
          data: {
            id: parseInt(form.id),
            name: form.name,
            email: form.email,
            puesto: form.puesto,
            area: form.area,
            antiguedad: parseInt(form.antiguedad)
          }
        } 
      });
      alert("¡Usuario creado exitosamente!");
      setForm({ id: '', name: '', email: '', puesto: '', area: '', antiguedad: '' });
      refetch(); 
    } catch (err) {
      console.error("Error al crear usuario:", err);
      alert("Error: " + err.message);
    }
  };

  // Función para Tickets
  const handleTicketSubmit = async (e) => {
    e.preventDefault();
    try {
      await createTicket({ 
        variables: { 
          data: {
            titulo: ticketForm.titulo,
            descripcion: ticketForm.descripcion,
            categoria: ticketForm.categoria,
            prioridad: ticketForm.prioridad,
            pedidoId: parseInt(ticketForm.pedido_id),
            clienteId: parseInt(ticketForm.cliente_id)
          } 
        } 
      });
      alert("¡Ticket creado exitosamente!");
      setTicketForm({ titulo: '', descripcion: '', categoria: '', prioridad: '', pedido_id: '', cliente_id: '' });
      refetch();
    } catch (err) {
      console.error("Error al crear ticket:", err);
      alert("Error: " + err.message);
    }
  };

  return (
    <div style={{ padding: '20px' }}>
      <h1>RetroVolt</h1>
      
      <h2>Registrar Usuario (GraphQL)</h2>
      <form onSubmit={handleSubmit} style={{ marginBottom: '20px', border: '1px solid #ccc', padding: '10px' }}>
        <input placeholder="ID" value={form.id} onChange={e => setForm({...form, id: e.target.value})} />
        <input placeholder="Nombre" value={form.name} onChange={e => setForm({...form, name: e.target.value})} />
        <input placeholder="Email" value={form.email} onChange={e => setForm({...form, email: e.target.value})} />
        <input placeholder="Puesto" value={form.puesto} onChange={e => setForm({...form, puesto: e.target.value})} />
        <input placeholder="Área" value={form.area} onChange={e => setForm({...form, area: e.target.value})} />
        <input placeholder="Antigüedad" value={form.antiguedad} onChange={e => setForm({...form, antiguedad: e.target.value})} />
        <button type="submit">Guardar Usuario</button>
      </form>

      <h2>Crear Ticket</h2>
        <form onSubmit={handleTicketSubmit} style={{ marginBottom: '20px', border: '1px solid #ddd', padding: '10px' }}>
          <input placeholder="Título" value={ticketForm.titulo} onChange={e => setTicketForm({...ticketForm, titulo: e.target.value})} />
          <input placeholder="Descripción" value={ticketForm.descripcion} onChange={e => setTicketForm({...ticketForm, descripcion: e.target.value})} />
          <input placeholder="Categoría" value={ticketForm.categoria} onChange={e => setTicketForm({...ticketForm, categoria: e.target.value})} />
          <input placeholder="Prioridad" value={ticketForm.prioridad} onChange={e => setTicketForm({...ticketForm, prioridad: e.target.value})} />
          <input placeholder="Pedido ID" type="number" value={ticketForm.pedido_id} onChange={e => setTicketForm({...ticketForm, pedido_id: e.target.value})} />
          <input placeholder="Cliente ID" type="number" value={ticketForm.cliente_id} onChange={e => setTicketForm({...ticketForm, cliente_id: e.target.value})} />
          <button type="submit">Crear Ticket</button>
        </form>

      <h2>Lista de Usuarios y Tickets</h2>
      {loading ? <p>Cargando datos...</p> : (
        <div style={{ display: 'flex', gap: '20px', flexWrap: 'wrap' }}>
          {data?.users?.map(user => (
            <div key={user.id} className="user-card" style={{ padding: '15px', marginBottom: '10px' }}>
              <h3>👤 {user.name}</h3>
              <p><strong>Área:</strong> {user.area}</p>
              <h4>Tickets asignados:</h4>
                {user.tickets?.length > 0 ? (
                  <ul>
                    {user.tickets.map(ticket => (
                      <li key={ticket.id}>{ticket.titulo} - <small>{ticket.estado}</small></li>
                    ))}
                  </ul>
                ) : <p><small>No tiene tickets.</small></p>}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default App;