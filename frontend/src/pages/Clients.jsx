import { useState, useEffect } from 'react'
import { clientsApi, usersApi, funnelApi, propertiesApi } from '../services/api'
import './Clients.css'

const Clients = () => {
  const [clients, setClients] = useState([])
  const [loading, setLoading] = useState(true)
  const [filter, setFilter] = useState('todos')
  const [showForm, setShowForm] = useState(false)
  const [editingClient, setEditingClient] = useState(null)
  const [users, setUsers] = useState([])
  const [funnels, setFunnels] = useState([])
  const [properties, setProperties] = useState([])
  const [formData, setFormData] = useState({
    nombre: '',
    correo: '',
    telefono: '',
    estado: 'abierto',
    clasificacion: '',
    propiedad_id: '',
    fuente: '',
    temperatura: 'frio',
    etapa_funnel: '',
    propietario_id: '',
    etiquetas: []
  })

  useEffect(() => {
    loadClients()
    loadUsers()
    loadFunnels()
    loadProperties()
  }, [filter])

  const loadClients = async () => {
    try {
      const params = filter !== 'todos' ? { estado: filter } : {}
      const res = await clientsApi.getAll(params)
      setClients(res.data)
    } catch (error) {
      console.error('Error cargando clientes:', error)
    } finally {
      setLoading(false)
    }
  }

  const loadUsers = async () => {
    try {
      const res = await usersApi.getAll({ activo: true, rol: 'asesor' })
      setUsers(res.data)
    } catch (error) {
      console.error('Error cargando usuarios:', error)
    }
  }

  const loadFunnels = async () => {
    try {
      const res = await funnelApi.getAll()
      if (res.data.length > 0) {
        setFunnels(res.data)
        // Cargar etapas del primer funnel
        const funnelRes = await funnelApi.getById(res.data[0].id)
        // Las etapas vendrán en el objeto funnel
      }
    } catch (error) {
      console.error('Error cargando funnels:', error)
    }
  }

  const loadProperties = async () => {
    try {
      const res = await propertiesApi.getAll({ activa: true })
      setProperties(res.data)
    } catch (error) {
      console.error('Error cargando propiedades:', error)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const data = {
        ...formData,
        propiedad_id: formData.propiedad_id ? parseInt(formData.propiedad_id) : null,
        etapa_funnel: formData.etapa_funnel ? parseInt(formData.etapa_funnel) : null,
        propietario_id: formData.propietario_id ? parseInt(formData.propietario_id) : null,
      }
      
      if (editingClient) {
        await clientsApi.update(editingClient.id, data)
      } else {
        await clientsApi.create(data)
      }
      
      setShowForm(false)
      setEditingClient(null)
      resetForm()
      loadClients()
    } catch (error) {
      console.error('Error guardando cliente:', error)
      alert(error.response?.data?.detail || 'Error al guardar el cliente')
    }
  }

  const handleEdit = (client) => {
    setEditingClient(client)
    setFormData({
      nombre: client.nombre || '',
      correo: client.correo || '',
      telefono: client.telefono || '',
      estado: client.estado || 'abierto',
      clasificacion: client.clasificacion || '',
      propiedad_id: client.propiedad_id || '',
      fuente: client.fuente || '',
      temperatura: client.temperatura || 'frio',
      etapa_funnel: client.etapa_funnel || '',
      propietario_id: client.propietario_id || '',
      etiquetas: client.etiquetas || []
    })
    setShowForm(true)
  }

  const handleDelete = async (id) => {
    if (window.confirm('¿Estás seguro de eliminar este cliente?')) {
      try {
        await clientsApi.delete(id)
        loadClients()
      } catch (error) {
        console.error('Error eliminando cliente:', error)
        alert('Error al eliminar el cliente')
      }
    }
  }

  const resetForm = () => {
    setFormData({
      nombre: '',
      correo: '',
      telefono: '',
      estado: 'abierto',
      clasificacion: '',
      propiedad_id: '',
      fuente: '',
      temperatura: 'frio',
      etapa_funnel: '',
      propietario_id: '',
      etiquetas: []
    })
  }

  if (loading) {
    return <div className="clients-loading">Cargando...</div>
  }

  return (
    <div className="clients">
      <div className="clients-header">
        <h1>Clientes</h1>
        <div className="header-actions">
          <select
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
            className="filter-select"
          >
            <option value="todos">Todos</option>
            <option value="abierto">Abiertos</option>
            <option value="cerrado">Cerrados</option>
            <option value="perdido">Perdidos</option>
          </select>
          <button className="btn-primary" onClick={() => {
            resetForm()
            setEditingClient(null)
            setShowForm(true)
          }}>
            + Nuevo Cliente
          </button>
        </div>
      </div>

      {showForm && (
        <div className="modal-overlay" onClick={() => {
          setShowForm(false)
          setEditingClient(null)
          resetForm()
        }}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <h2>{editingClient ? 'Editar Cliente' : 'Nuevo Cliente'}</h2>
            <form onSubmit={handleSubmit}>
              <div className="form-row">
                <div className="form-group">
                  <label>Nombre *</label>
                  <input
                    type="text"
                    value={formData.nombre}
                    onChange={(e) => setFormData({...formData, nombre: e.target.value})}
                    required
                  />
                </div>
                <div className="form-group">
                  <label>Correo</label>
                  <input
                    type="email"
                    value={formData.correo}
                    onChange={(e) => setFormData({...formData, correo: e.target.value})}
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label>Teléfono</label>
                  <input
                    type="tel"
                    value={formData.telefono}
                    onChange={(e) => setFormData({...formData, telefono: e.target.value})}
                  />
                </div>
                <div className="form-group">
                  <label>Estado</label>
                  <select
                    value={formData.estado}
                    onChange={(e) => setFormData({...formData, estado: e.target.value})}
                  >
                    <option value="abierto">Abierto</option>
                    <option value="cerrado">Cerrado</option>
                    <option value="perdido">Perdido</option>
                    <option value="abandonado">Abandonado</option>
                  </select>
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label>Fuente</label>
                  <input
                    type="text"
                    value={formData.fuente}
                    onChange={(e) => setFormData({...formData, fuente: e.target.value})}
                    placeholder="Facebook, Google Ads, etc."
                  />
                </div>
                <div className="form-group">
                  <label>Temperatura</label>
                  <select
                    value={formData.temperatura}
                    onChange={(e) => setFormData({...formData, temperatura: e.target.value})}
                  >
                    <option value="frio">Frío</option>
                    <option value="tibio">Tibio</option>
                    <option value="caliente">Caliente</option>
                  </select>
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label>Asesor</label>
                  <select
                    value={formData.propietario_id}
                    onChange={(e) => setFormData({...formData, propietario_id: e.target.value})}
                  >
                    <option value="">Sin asignar</option>
                    {users.map(user => (
                      <option key={user.id} value={user.id}>{user.nombre}</option>
                    ))}
                  </select>
                </div>
                <div className="form-group">
                  <label>Propiedad de Interés</label>
                  <select
                    value={formData.propiedad_id}
                    onChange={(e) => setFormData({...formData, propiedad_id: e.target.value})}
                  >
                    <option value="">Sin propiedad</option>
                    {properties.map(prop => (
                      <option key={prop.id} value={prop.id}>{prop.nombre}</option>
                    ))}
                  </select>
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label>Clasificación</label>
                  <select
                    value={formData.clasificacion}
                    onChange={(e) => setFormData({...formData, clasificacion: e.target.value})}
                  >
                    <option value="">Seleccionar</option>
                    <option value="Venta">Venta</option>
                    <option value="Arriendo">Arriendo</option>
                  </select>
                </div>
                <div className="form-group">
                  <label>Etapa Funnel</label>
                  <select
                    value={formData.etapa_funnel}
                    onChange={(e) => setFormData({...formData, etapa_funnel: e.target.value})}
                  >
                    <option value="">Sin etapa</option>
                    {/* Las etapas se cargarán cuando se implemente completamente */}
                  </select>
                </div>
              </div>

              <div className="form-actions">
                <button type="button" className="btn-secondary" onClick={() => {
                  setShowForm(false)
                  setEditingClient(null)
                  resetForm()
                }}>
                  Cancelar
                </button>
                <button type="submit" className="btn-primary">
                  {editingClient ? 'Actualizar' : 'Crear'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      <div className="clients-table">
        <table>
          <thead>
            <tr>
              <th>Nombre</th>
              <th>Contacto</th>
              <th>Estado</th>
              <th>Temperatura</th>
              <th>Fuente</th>
              <th>Asesor</th>
              <th>Fecha Creación</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            {clients.length === 0 ? (
              <tr>
                <td colSpan="8" style={{textAlign: 'center', padding: '40px'}}>
                  No hay clientes registrados
                </td>
              </tr>
            ) : (
              clients.map(client => (
                <tr key={client.id}>
                  <td>{client.nombre}</td>
                  <td>
                    {client.telefono || client.correo || '-'}
                  </td>
                  <td>
                    <span className={`status status-${client.estado}`}>
                      {client.estado}
                    </span>
                  </td>
                  <td>
                    <span className={`temp temp-${client.temperatura}`}>
                      {client.temperatura}
                    </span>
                  </td>
                  <td>{client.fuente || '-'}</td>
                  <td>{client.propietario_id ? `ID: ${client.propietario_id}` : '-'}</td>
                  <td>
                    {new Date(client.fecha_creacion).toLocaleDateString('es-ES')}
                  </td>
                  <td>
                    <div className="action-buttons">
                      <button className="btn-action btn-edit" onClick={() => handleEdit(client)}>
                        Editar
                      </button>
                      <button className="btn-action btn-delete" onClick={() => handleDelete(client.id)}>
                        Eliminar
                      </button>
                    </div>
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>
    </div>
  )
}

export default Clients
