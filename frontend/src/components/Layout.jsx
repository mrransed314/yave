import { useState } from 'react'
import { Link, useLocation, useNavigate } from 'react-router-dom'
import { authApi } from '../services/auth'
import Notifications from './Notifications'
import './Layout.css'

const Layout = ({ children }) => {
  const location = useLocation()
  const navigate = useNavigate()
  const [isSidebarOpen, setIsSidebarOpen] = useState(true)
  const user = JSON.parse(localStorage.getItem('user') || '{}')
  const userRole = localStorage.getItem('userRole') || 'asesor'
  const isAdmin = userRole === 'admin'

  const handleLogout = () => {
    authApi.logout()
  }

  const mainMenuItems = [
    { path: '/dashboard', label: 'Dashboard', icon: '📊' },
    { path: '/clients', label: 'Clientes', icon: '👥' },
    { path: '/properties', label: 'Propiedades', icon: '🏠' },
    { path: '/chat', label: 'Chat', icon: '💬' },
    { path: '/funnel', label: 'Funnel', icon: '🔀' },
    { path: '/calendar', label: 'Calendario', icon: '📅' },
  ]

  const [expandedItems, setExpandedItems] = useState([])

  const toggleSubmenu = (itemLabel) => {
    setExpandedItems(prev => 
      prev.includes(itemLabel) 
        ? prev.filter(label => label !== itemLabel)
        : [...prev, itemLabel]
    )
  }

  return (
    <div className="layout">
      <aside className={`sidebar ${isSidebarOpen ? 'open' : 'closed'}`}>
        <div className="sidebar-header">
          {isSidebarOpen && <h2>YAVE CRM</h2>}
          <button 
            className="sidebar-toggle"
            onClick={() => setIsSidebarOpen(!isSidebarOpen)}
            title={isSidebarOpen ? 'Colapsar' : 'Expandir'}
          >
            {isSidebarOpen ? '◀' : '▶'}
          </button>
        </div>
        
        <nav className="sidebar-nav">
          <div className="nav-section">
            {isSidebarOpen && <div className="nav-section-title">MENÚ PRINCIPAL</div>}
            {mainMenuItems.map(item => (
              <Link
                key={item.path}
                to={item.path}
                className={`nav-item ${location.pathname === item.path ? 'active' : ''}`}
                data-label={item.label}
                title={!isSidebarOpen ? item.label : ''}
              >
                <span className="nav-icon">{item.icon}</span>
                {isSidebarOpen && <span className="nav-label">{item.label}</span>}
              </Link>
            ))}
          </div>
        </nav>

        <div className="sidebar-footer">
          <div className="user-info">
            <div className="user-avatar">{user.nombre?.charAt(0) || 'U'}</div>
            {isSidebarOpen && (
              <div className="user-details">
                <div className="user-name">{user.nombre || 'Usuario'}</div>
                <div className="user-role">{userRole}</div>
              </div>
            )}
          </div>
          <button className="logout-btn" onClick={handleLogout}>
            {isSidebarOpen ? 'Cerrar Sesión' : '🚪'}
          </button>
        </div>
      </aside>

      <main className="main-content">
        <div className="main-header">
          <Notifications />
        </div>
        {children}
      </main>
    </div>
  )
}

export default Layout
