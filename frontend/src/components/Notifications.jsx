import { useState, useEffect } from 'react'
import { notificationsApi } from '../services/api'
import './Notifications.css'

const Notifications = () => {
  const [notifications, setNotifications] = useState([])
  const [unreadCount, setUnreadCount] = useState(0)
  const [isOpen, setIsOpen] = useState(false)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    loadNotifications()
    loadUnreadCount()
    
    // Actualizar cada 30 segundos
    const interval = setInterval(() => {
      loadNotifications()
      loadUnreadCount()
    }, 30000)
    
    return () => clearInterval(interval)
  }, [])

  const loadNotifications = async () => {
    try {
      const res = await notificationsApi.getAll({ limit: 20 })
      setNotifications(res.data)
    } catch (error) {
      console.error('Error cargando notificaciones:', error)
    } finally {
      setLoading(false)
    }
  }

  const loadUnreadCount = async () => {
    try {
      const res = await notificationsApi.getUnreadCount()
      setUnreadCount(res.data.count)
    } catch (error) {
      console.error('Error cargando conteo:', error)
    }
  }

  const handleMarkAsRead = async (id) => {
    try {
      await notificationsApi.markAsRead(id)
      loadNotifications()
      loadUnreadCount()
    } catch (error) {
      console.error('Error marcando notificación:', error)
    }
  }

  const handleMarkAllAsRead = async () => {
    try {
      await notificationsApi.markAllAsRead()
      loadNotifications()
      loadUnreadCount()
    } catch (error) {
      console.error('Error marcando todas:', error)
    }
  }

  const handleNotificationClick = (notification) => {
    if (!notification.leida) {
      handleMarkAsRead(notification.id)
    }
    if (notification.url_accion) {
      window.location.href = notification.url_accion
    }
  }

  return (
    <div className="notifications-container">
      <button 
        className="notifications-button"
        onClick={() => setIsOpen(!isOpen)}
        title="Notificaciones"
      >
        🔔
        {unreadCount > 0 && (
          <span className="notification-badge">{unreadCount}</span>
        )}
      </button>

      {isOpen && (
        <>
          <div className="notifications-overlay" onClick={() => setIsOpen(false)} />
          <div className="notifications-panel">
            <div className="notifications-header">
              <h3>Notificaciones</h3>
              {unreadCount > 0 && (
                <button 
                  className="mark-all-read"
                  onClick={handleMarkAllAsRead}
                >
                  Marcar todas como leídas
                </button>
              )}
            </div>

            <div className="notifications-list">
              {loading ? (
                <div className="notifications-loading">Cargando...</div>
              ) : notifications.length === 0 ? (
                <div className="notifications-empty">
                  No hay notificaciones
                </div>
              ) : (
                notifications.map(notif => (
                  <div
                    key={notif.id}
                    className={`notification-item ${!notif.leida ? 'unread' : ''}`}
                    onClick={() => handleNotificationClick(notif)}
                  >
                    <div className="notification-icon">
                      {notif.tipo === 'tarea' && '✅'}
                      {notif.tipo === 'cita' && '📅'}
                      {notif.tipo === 'mensaje' && '💬'}
                      {notif.tipo === 'sistema' && '⚙️'}
                      {!['tarea', 'cita', 'mensaje', 'sistema'].includes(notif.tipo) && '🔔'}
                    </div>
                    <div className="notification-content">
                      <div className="notification-title">{notif.titulo}</div>
                      <div className="notification-message">{notif.mensaje}</div>
                      <div className="notification-time">
                        {new Date(notif.fecha_creacion).toLocaleString('es-ES')}
                      </div>
                    </div>
                    {!notif.leida && (
                      <div className="notification-dot"></div>
                    )}
                  </div>
                ))
              )}
            </div>
          </div>
        </>
      )}
    </div>
  )
}

export default Notifications
