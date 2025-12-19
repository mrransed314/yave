import { useState, useEffect } from 'react'
import { clientsApi, chatApi, aiApi } from '../services/api'
import './ChatView.css'

const ChatView = () => {
  const [clients, setClients] = useState([])
  const [selectedClient, setSelectedClient] = useState(null)
  const [messages, setMessages] = useState([])
  const [newMessage, setNewMessage] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadClients()
  }, [])

  useEffect(() => {
    if (selectedClient) {
      loadMessages(selectedClient.id)
    }
  }, [selectedClient])

  const loadClients = async () => {
    try {
      const res = await clientsApi.getAll({ estado: 'abierto' })
      setClients(res.data)
      if (res.data.length > 0 && !selectedClient) {
        setSelectedClient(res.data[0])
      }
    } catch (error) {
      console.error('Error cargando clientes:', error)
    } finally {
      setLoading(false)
    }
  }

  const loadMessages = async (clientId) => {
    try {
      const res = await chatApi.getByClient(clientId)
      setMessages(res.data)
    } catch (error) {
      console.error('Error cargando mensajes:', error)
    }
  }

  const sendMessage = async () => {
    if (!newMessage.trim() || !selectedClient) return

    try {
      await chatApi.create({
        cliente_id: selectedClient.id,
        mensaje: newMessage,
        es_cliente: false,
        tipo: 'texto',
      })
      setNewMessage('')
      loadMessages(selectedClient.id)

      // Opcional: Generar respuesta automática con IA
      try {
        const aiResponse = await aiApi.generateResponse(newMessage, selectedClient.id)
        if (aiResponse.data?.response) {
          // Opcional: enviar respuesta automática del bot
          // await chatApi.create({
          //   cliente_id: selectedClient.id,
          //   mensaje: aiResponse.data.response,
          //   es_cliente: false,
          //   es_bot: true,
          //   tipo: 'texto',
          // })
        }
      } catch (aiError) {
        console.error('Error con IA:', aiError)
      }
    } catch (error) {
      console.error('Error enviando mensaje:', error)
      alert(error.response?.data?.detail || 'Error al enviar el mensaje')
    }
  }

  if (loading) {
    return <div className="chat-loading">Cargando...</div>
  }

  const [activeTab, setActiveTab] = useState('info')

  return (
    <div className="chat-view">
      <div className="chat-clients">
        {/* ... existing client list ... */}
        <h2>Conversaciones</h2>
        <div className="clients-list">
          {clients.map(client => (
            <div
              key={client.id}
              className={`client-item ${selectedClient?.id === client.id ? 'active' : ''}`}
              onClick={() => setSelectedClient(client)}
            >
              <div className="client-avatar">{client.nombre.charAt(0).toUpperCase()}</div>
              <div className="client-info">
                <h4>{client.nombre}</h4>
                <div className="client-badges">
                  {client.requires_action && <span className="dot-red"></span>}
                  <span className="source-small">{client.fuente}</span>
                </div>
              </div>
            </div>
          ))}
        </div>
      </div>

      {selectedClient && (
        <div className="chat-main">
          <div className="chat-window">
            <div className="chat-header">
              <div className="client-top-info">
                <h3>{selectedClient.nombre}</h3>
                <div className="chat-actions">
                  <button title="Llamar">📞</button>
                  <button title="Pausar IA">🤖</button>
                </div>
              </div>
            </div>

            <div className="chat-messages">
              {messages.map(msg => (
                <div key={msg.id} className={`message ${msg.es_cliente ? 'client' : 'agent'}`}>
                  <p>{msg.mensaje}</p>
                </div>
              ))}
            </div>

            <div className="chat-input">
              <input
                type="text"
                value={newMessage}
                onChange={(e) => setNewMessage(e.target.value)}
                onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
                placeholder="Escribe un mensaje..."
              />
              <button onClick={sendMessage}>Enviar</button>
            </div>
          </div>

          <div className="client-details-panel">
            <div className="details-tabs">
              <button className={activeTab === 'info' ? 'active' : ''} onClick={() => setActiveTab('info')}>Información</button>
              <button className={activeTab === 'appointments' ? 'active' : ''} onClick={() => setActiveTab('appointments')}>Citas</button>
              <button className={activeTab === 'tasks' ? 'active' : ''} onClick={() => setActiveTab('tasks')}>Tareas</button>
              <button className={activeTab === 'notes' ? 'active' : ''} onClick={() => setActiveTab('notes')}>Notas</button>
              <button className={activeTab === 'payments' ? 'active' : ''} onClick={() => setActiveTab('payments')}>Pagos</button>
            </div>

            <div className="details-content">
              {activeTab === 'info' && (
                <div className="info-tab">
                  <div className="info-group">
                    <label>Teléfono</label>
                    <p>{selectedClient.telefono || 'No registrado'}</p>
                  </div>
                  <div className="info-group">
                    <label>Correo</label>
                    <p>{selectedClient.correo || 'No registrado'}</p>
                  </div>
                  <div className="info-group">
                    <label>Intención</label>
                    <p>{selectedClient.intention || 'Pendiente IA'}</p>
                  </div>
                  <div className="info-group">
                    <label>Score</label>
                    <div className="progress-bar">
                      <div className="progress" style={{ width: `${selectedClient.score}%` }}></div>
                    </div>
                  </div>
                </div>
              )}
              {/* Other tabs can be implemented similarly */}
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default ChatView
