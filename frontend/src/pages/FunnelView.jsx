import { useState, useEffect } from 'react'
import { funnelApi, clientsApi } from '../services/api'
import './FunnelView.css'

const FunnelView = () => {
  const [funnels, setFunnels] = useState([])
  const [selectedFunnel, setSelectedFunnel] = useState(null)
  const [clients, setClients] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadFunnels()
    loadClients()
  }, [])

  useEffect(() => {
    if (funnels.length > 0 && !selectedFunnel) {
      setSelectedFunnel(funnels[0])
    }
  }, [funnels])

  const loadFunnels = async () => {
    try {
      const res = await funnelApi.getAll({ activo: true })
      setFunnels(res.data)
    } catch (error) {
      console.error('Error cargando funnels:', error)
    } finally {
      setLoading(false)
    }
  }

  const loadClients = async () => {
    try {
      const res = await clientsApi.getAll()
      setClients(res.data)
    } catch (error) {
      console.error('Error cargando clientes:', error)
    }
  }

  const getClientsByStage = (stageId) => {
    return clients.filter(c => c.etapa_funnel === stageId)
  }

  if (loading) {
    return <div className="funnel-loading">Cargando...</div>
  }

  if (!selectedFunnel) {
    return <div className="funnel-empty">No hay funnels disponibles</div>
  }

  return (
    <div className="funnel-view">
      <div className="funnel-header">
        <h1>Funnel de Ventas</h1>
        <select
          value={selectedFunnel.id}
          onChange={(e) => {
            const funnel = funnels.find(f => f.id === parseInt(e.target.value))
            setSelectedFunnel(funnel)
          }}
          className="funnel-select"
        >
          {funnels.map(funnel => (
            <option key={funnel.id} value={funnel.id}>
              {funnel.nombre}
            </option>
          ))}
        </select>
      </div>

      <div className="funnel-board">
        {selectedFunnel.stages
          .sort((a, b) => a.orden - b.orden)
          .map(stage => {
            const stageClients = getClientsByStage(stage.id)
            return (
              <div key={stage.id} className="funnel-column">
                <div className="funnel-column-header">
                  <h3>{stage.nombre}</h3>
                  <span className="client-count">{stageClients.length}</span>
                </div>
                <div className="funnel-column-content">
                  {stageClients.map(client => (
                    <div key={client.id} className="client-card">
                      <h4>{client.nombre}</h4>
                      <p>{client.telefono || client.correo}</p>
                      <div className="client-card-badges">
                        {client.requires_action && <span className="badge badge-error">Requiere Acción</span>}
                        {client.ai_active ?
                          <span className="badge badge-info">IA Activa</span> :
                          <span className="badge badge-warning">IA Pausada</span>
                        }
                      </div>
                      <div className="client-tags">
                        {client.temperatura && (
                          <span className={`tag temp-${client.temperatura}`}>
                            {client.temperatura}
                          </span>
                        )}
                        {client.fuente && (
                          <span className="tag source-tag">{client.fuente}</span>
                        )}
                      </div>
                      <div className="client-card-footer">
                        <span className={`task-indicator ${client.score > 70 ? 'task-urgent' : client.score > 30 ? 'task-pending' : ''}`}>
                          Score: {client.score}
                        </span>
                      </div>
                    </div>
                  ))}
                </div>
              </div>
            )
          })}
      </div>
    </div>
  )
}

export default FunnelView



