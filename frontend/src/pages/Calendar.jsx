import { useState, useEffect } from 'react'
import { appointmentsApi, clientsApi, usersApi } from '../services/api'
import './Calendar.css'

const Calendar = () => {
  const [appointments, setAppointments] = useState([])
  const [loading, setLoading] = useState(true)
  const [view, setView] = useState('month')
  const [currentDate, setCurrentDate] = useState(new Date())
  const [showForm, setShowForm] = useState(false)
  const [editingAppointment, setEditingAppointment] = useState(null)
  const [clients, setClients] = useState([])
  const [users, setUsers] = useState([])
  const [formData, setFormData] = useState({
    titulo: '',
    descripcion: '',
    fecha_hora: '',
    tipo: 'fisica',
    estado: 'pendiente',
    cliente_id: '',
    asesor_id: '',
    direccion: '',
    link_virtual: ''
  })

  useEffect(() => {
    loadAppointments()
    loadClients()
    loadUsers()
  }, [currentDate])

  const loadAppointments = async () => {
    try {
      const res = await appointmentsApi.getAll()
      setAppointments(res.data)
    } catch (error) {
      console.error('Error cargando citas:', error)
    } finally {
      setLoading(false)
    }
  }

  const loadClients = async () => {
    try {
      const res = await clientsApi.getAll({ estado: 'abierto' })
      setClients(res.data)
    } catch (error) {
      console.error('Error cargando clientes:', error)
    }
  }

  const loadUsers = async () => {
    try {
      const res = await usersApi.getAll({ activo: true })
      setUsers(res.data)
    } catch (error) {
      console.error('Error cargando usuarios:', error)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const data = {
        ...formData,
        cliente_id: parseInt(formData.cliente_id),
        asesor_id: formData.asesor_id ? parseInt(formData.asesor_id) : null,
        fecha_hora: new Date(formData.fecha_hora).toISOString()
      }
      
      if (editingAppointment) {
        await appointmentsApi.update(editingAppointment.id, data)
      } else {
        await appointmentsApi.create(data)
      }
      
      setShowForm(false)
      setEditingAppointment(null)
      resetForm()
      loadAppointments()
    } catch (error) {
      console.error('Error guardando cita:', error)
      alert(error.response?.data?.detail || 'Error al guardar la cita')
    }
  }

  const handleEdit = (appointment) => {
    setEditingAppointment(appointment)
    const date = new Date(appointment.fecha_hora)
    const localDateTime = new Date(date.getTime() - date.getTimezoneOffset() * 60000)
      .toISOString()
      .slice(0, 16)
    
    setFormData({
      titulo: appointment.titulo || '',
      descripcion: appointment.descripcion || '',
      fecha_hora: localDateTime,
      tipo: appointment.tipo || 'fisica',
      estado: appointment.estado || 'pendiente',
      cliente_id: appointment.cliente_id || '',
      asesor_id: appointment.asesor_id || '',
      direccion: appointment.direccion || '',
      link_virtual: appointment.link_virtual || ''
    })
    setShowForm(true)
  }

  const handleDelete = async (id) => {
    if (window.confirm('¿Estás seguro de eliminar esta cita?')) {
      try {
        await appointmentsApi.delete(id)
        loadAppointments()
      } catch (error) {
        console.error('Error eliminando cita:', error)
        alert('Error al eliminar la cita')
      }
    }
  }

  const resetForm = () => {
    const now = new Date()
    const localDateTime = new Date(now.getTime() - now.getTimezoneOffset() * 60000)
      .toISOString()
      .slice(0, 16)
    
    setFormData({
      titulo: '',
      descripcion: '',
      fecha_hora: localDateTime,
      tipo: 'fisica',
      estado: 'pendiente',
      cliente_id: '',
      asesor_id: '',
      direccion: '',
      link_virtual: ''
    })
  }

  const getDaysInMonth = () => {
    const year = currentDate.getFullYear()
    const month = currentDate.getMonth()
    const firstDay = new Date(year, month, 1)
    const lastDay = new Date(year, month + 1, 0)
    const daysInMonth = lastDay.getDate()
    const startingDayOfWeek = firstDay.getDay()
    
    const days = []
    
    // Días del mes anterior
    for (let i = startingDayOfWeek - 1; i >= 0; i--) {
      const date = new Date(year, month, -i)
      days.push({ date, isCurrentMonth: false })
    }
    
    // Días del mes actual
    for (let day = 1; day <= daysInMonth; day++) {
      const date = new Date(year, month, day)
      days.push({ date, isCurrentMonth: true })
    }
    
    // Días del mes siguiente para completar la cuadrícula
    const remainingDays = 42 - days.length
    for (let day = 1; day <= remainingDays; day++) {
      const date = new Date(year, month + 1, day)
      days.push({ date, isCurrentMonth: false })
    }
    
    return days
  }

  const getAppointmentsForDate = (date) => {
    return appointments.filter(apt => {
      const aptDate = new Date(apt.fecha_hora)
      return aptDate.toDateString() === date.toDateString()
    })
  }

  const navigateMonth = (direction) => {
    setCurrentDate(new Date(currentDate.getFullYear(), currentDate.getMonth() + direction, 1))
  }

  if (loading) {
    return <div className="calendar-loading">Cargando...</div>
  }

  const days = getDaysInMonth()
  const monthNames = ['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio', 
                      'Julio', 'Agosto', 'Septiembre', 'Octubre', 'Noviembre', 'Diciembre']

  return (
    <div className="calendar">
      <div className="calendar-header">
        <h1>Calendario</h1>
        <div className="header-actions">
          <div className="view-selector">
            <button 
              className={view === 'day' ? 'active' : ''}
              onClick={() => setView('day')}
            >
              Día
            </button>
            <button 
              className={view === 'week' ? 'active' : ''}
              onClick={() => setView('week')}
            >
              Semana
            </button>
            <button 
              className={view === 'month' ? 'active' : ''}
              onClick={() => setView('month')}
            >
              Mes
            </button>
          </div>
          <button className="btn-primary" onClick={() => {
            resetForm()
            setEditingAppointment(null)
            setShowForm(true)
          }}>
            + Nueva Cita
          </button>
        </div>
      </div>

      {showForm && (
        <div className="modal-overlay" onClick={() => {
          setShowForm(false)
          setEditingAppointment(null)
          resetForm()
        }}>
          <div className="modal-content" onClick={(e) => e.stopPropagation()}>
            <h2>{editingAppointment ? 'Editar Cita' : 'Nueva Cita'}</h2>
            <form onSubmit={handleSubmit}>
              <div className="form-group">
                <label>Título *</label>
                <input
                  type="text"
                  value={formData.titulo}
                  onChange={(e) => setFormData({...formData, titulo: e.target.value})}
                  required
                />
              </div>

              <div className="form-group">
                <label>Descripción</label>
                <textarea
                  value={formData.descripcion}
                  onChange={(e) => setFormData({...formData, descripcion: e.target.value})}
                  rows="3"
                />
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label>Fecha y Hora *</label>
                  <input
                    type="datetime-local"
                    value={formData.fecha_hora}
                    onChange={(e) => setFormData({...formData, fecha_hora: e.target.value})}
                    required
                  />
                </div>
                <div className="form-group">
                  <label>Tipo</label>
                  <select
                    value={formData.tipo}
                    onChange={(e) => setFormData({...formData, tipo: e.target.value})}
                  >
                    <option value="fisica">Física</option>
                    <option value="virtual">Virtual</option>
                  </select>
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label>Cliente *</label>
                  <select
                    value={formData.cliente_id}
                    onChange={(e) => setFormData({...formData, cliente_id: e.target.value})}
                    required
                  >
                    <option value="">Seleccionar cliente</option>
                    {clients.map(client => (
                      <option key={client.id} value={client.id}>{client.nombre}</option>
                    ))}
                  </select>
                </div>
                <div className="form-group">
                  <label>Asesor</label>
                  <select
                    value={formData.asesor_id}
                    onChange={(e) => setFormData({...formData, asesor_id: e.target.value})}
                  >
                    <option value="">Sin asignar</option>
                    {users.map(user => (
                      <option key={user.id} value={user.id}>{user.nombre}</option>
                    ))}
                  </select>
                </div>
              </div>

              {formData.tipo === 'fisica' ? (
                <div className="form-group">
                  <label>Dirección</label>
                  <input
                    type="text"
                    value={formData.direccion}
                    onChange={(e) => setFormData({...formData, direccion: e.target.value})}
                  />
                </div>
              ) : (
                <div className="form-group">
                  <label>Link Virtual</label>
                  <input
                    type="url"
                    value={formData.link_virtual}
                    onChange={(e) => setFormData({...formData, link_virtual: e.target.value})}
                    placeholder="https://meet.google.com/..."
                  />
                </div>
              )}

              <div className="form-group">
                <label>Estado</label>
                <select
                  value={formData.estado}
                  onChange={(e) => setFormData({...formData, estado: e.target.value})}
                >
                  <option value="pendiente">Pendiente</option>
                  <option value="confirmada">Confirmada</option>
                  <option value="completada">Completada</option>
                  <option value="cancelada">Cancelada</option>
                </select>
              </div>

              <div className="form-actions">
                <button type="button" className="btn-secondary" onClick={() => {
                  setShowForm(false)
                  setEditingAppointment(null)
                  resetForm()
                }}>
                  Cancelar
                </button>
                <button type="submit" className="btn-primary">
                  {editingAppointment ? 'Actualizar' : 'Crear'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {view === 'month' && (
        <div className="calendar-month-view">
          <div className="month-navigation">
            <button onClick={() => navigateMonth(-1)}>←</button>
            <h2>{monthNames[currentDate.getMonth()]} {currentDate.getFullYear()}</h2>
            <button onClick={() => navigateMonth(1)}>→</button>
          </div>
          
          <div className="calendar-grid">
            <div className="calendar-weekdays">
              {['Dom', 'Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb'].map(day => (
                <div key={day} className="weekday">{day}</div>
              ))}
            </div>
            
            <div className="calendar-days">
              {days.map((day, index) => {
                const dayAppointments = getAppointmentsForDate(day.date)
                return (
                  <div
                    key={index}
                    className={`calendar-day ${!day.isCurrentMonth ? 'other-month' : ''} ${
                      day.date.toDateString() === new Date().toDateString() ? 'today' : ''
                    }`}
                  >
                    <div className="day-number">{day.date.getDate()}</div>
                    <div className="day-appointments">
                      {dayAppointments.slice(0, 3).map(apt => (
                        <div
                          key={apt.id}
                          className="appointment-badge"
                          onClick={() => handleEdit(apt)}
                          title={apt.titulo}
                        >
                          {new Date(apt.fecha_hora).toLocaleTimeString('es-ES', {hour: '2-digit', minute: '2-digit'})} - {apt.titulo}
                        </div>
                      ))}
                      {dayAppointments.length > 3 && (
                        <div className="more-appointments">+{dayAppointments.length - 3} más</div>
                      )}
                    </div>
                  </div>
                )
              })}
            </div>
          </div>
        </div>
      )}

      {view === 'week' && (
        <div className="calendar-week-view">
          <p>Vista de semana - {appointments.length} citas programadas</p>
          <div className="appointments-list">
            {appointments.map(apt => (
              <div key={apt.id} className="appointment-item">
                <div className="appointment-time">
                  {new Date(apt.fecha_hora).toLocaleString('es-ES')}
                </div>
                <div className="appointment-title">{apt.titulo}</div>
                <div className="appointment-status">{apt.estado}</div>
                <div className="appointment-actions">
                  <button className="btn-action btn-edit" onClick={() => handleEdit(apt)}>Editar</button>
                  <button className="btn-action btn-delete" onClick={() => handleDelete(apt.id)}>Eliminar</button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {view === 'day' && (
        <div className="calendar-day-view">
          <p>Vista de día - {appointments.length} citas programadas</p>
          <div className="appointments-list">
            {appointments.map(apt => (
              <div key={apt.id} className="appointment-item">
                <div className="appointment-time">
                  {new Date(apt.fecha_hora).toLocaleString('es-ES')}
                </div>
                <div className="appointment-title">{apt.titulo}</div>
                <div className="appointment-status">{apt.estado}</div>
                <div className="appointment-actions">
                  <button className="btn-action btn-edit" onClick={() => handleEdit(apt)}>Editar</button>
                  <button className="btn-action btn-delete" onClick={() => handleDelete(apt.id)}>Eliminar</button>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default Calendar
