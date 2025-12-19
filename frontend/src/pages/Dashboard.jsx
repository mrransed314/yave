import { useState, useEffect } from 'react'
import { dashboardApi } from '../services/api'
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'
import './Dashboard.css'

const Dashboard = () => {
  const [loading, setLoading] = useState(true)
  const [dateRange, setDateRange] = useState({
    desde: new Date(Date.now() - 30 * 24 * 60 * 60 * 1000).toISOString().split('T')[0],
    hasta: new Date().toISOString().split('T')[0]
  })
  
  // Datos principales
  const [stats, setStats] = useState(null)
  const [funnelData, setFunnelData] = useState([])
  const [phaseDistribution, setPhaseDistribution] = useState({ total: 0, distribution: [] })
  const [leadSources, setLeadSources] = useState({ data: [], total: 0 })
  const [manualActions, setManualActions] = useState({ telefono: 0, sms: 0, total_pendiente: 0 })
  const [googleAnalytics, setGoogleAnalytics] = useState(null)
  const [tasks, setTasks] = useState([])

  useEffect(() => {
    loadDashboardData()
  }, [dateRange])

  const loadDashboardData = async () => {
    try {
      setLoading(true)
      const params = {
        fecha_desde: dateRange.desde,
        fecha_hasta: dateRange.hasta
      }

      const [
        statsRes,
        funnelRes,
        phaseRes,
        sourcesRes,
        actionsRes,
        analyticsRes,
        tasksRes
      ] = await Promise.all([
        dashboardApi.getStats(params),
        dashboardApi.getFunnelDistribution(params),
        dashboardApi.getPhaseDistribution(params),
        dashboardApi.getLeadSourcesReport(params),
        dashboardApi.getManualActions(),
        dashboardApi.getGoogleAnalytics(),
        dashboardApi.getTasks({ estado: 'pendiente', limit: 10 })
      ])

      setStats(statsRes.data)
      setFunnelData(funnelRes.data || [])
      setPhaseDistribution(phaseRes.data || { total: 0, distribution: [] })
      setLeadSources(sourcesRes.data || { data: [], total: 0 })
      setManualActions(actionsRes.data || { telefono: 0, sms: 0, total_pendiente: 0 })
      setGoogleAnalytics(analyticsRes.data)
      setTasks(tasksRes.data || [])
    } catch (error) {
      console.error('Error cargando datos del dashboard:', error)
    } finally {
      setLoading(false)
    }
  }

  const formatNumber = (value) => {
    if (value >= 1000000000) {
      return `${(value / 1000000000).toFixed(2)}B`
    } else if (value >= 1000000) {
      return `${(value / 1000000).toFixed(2)}M`
    } else if (value >= 1000) {
      return `${(value / 1000).toFixed(2)}K`
    }
    return value.toString()
  }

  const formatCurrency = (value) => {
    if (value >= 1000000000) {
      return `$${(value / 1000000000).toFixed(2)}B`
    } else if (value >= 1000000) {
      return `$${(value / 1000000).toFixed(2)}M`
    } else if (value >= 1000) {
      return `$${(value / 1000).toFixed(2)}K`
    }
    return `$${value.toLocaleString()}`
  }

  // Colores para gráficos
  const COLORS = {
    abierto: '#3b82f6',
    perdido: '#64748b',
    abandonado: '#a855f7',
    ganado: '#10b981'
  }

  const PIE_COLORS = ['#3b82f6', '#64748b', '#a855f7', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6']

  // Datos para gráfico de estado de oportunidad
  const estadoData = stats ? [
    { name: 'Open', value: stats.estado_distribucion?.abierto || 0, color: COLORS.abierto },
    { name: 'Lost', value: stats.estado_distribucion?.perdido || 0, color: COLORS.perdido },
    { name: 'Abandoned', value: stats.estado_distribucion?.abandonado || 0, color: COLORS.abandonado },
    { name: 'Won', value: stats.estado_distribucion?.ganado || 0, color: COLORS.ganado }
  ].filter(item => item.value > 0) : []

  // Datos para gráfico de valor de oportunidad
  const valorData = stats ? [
    { name: 'Ingreso total', value: stats.valor_pipeline || 0 },
    { name: 'Abandono', value: (stats.valor_pipeline || 0) * 0.05 }
  ] : []

  // Preparar datos del funnel con valores
  const funnelChartData = funnelData.map(item => ({
    name: item.name,
    value: item.total_value || item.value || 0
  }))

  // Datos para gráfico de tasa de conversión
  const totalOportunidades = stats ? (stats.oportunidades || 0) : 0
  const conversionRate = totalOportunidades > 0 
    ? ((stats?.clientes_ganados || 0) / totalOportunidades * 100).toFixed(2)
    : '0.00'
  
  // Datos para el gráfico de conversión (usar el porcentaje como valor)
  const conversionData = [{ name: 'Conversión', value: parseFloat(conversionRate) }]

  if (loading) {
    return <div className="dashboard-loading">Cargando...</div>
  }

  if (!stats) {
    return <div className="dashboard-error">Error cargando datos</div>
  }

  return (
    <div className="dashboard">
      <div className="dashboard-header">
        <h1>Dashboard</h1>
        <div className="header-actions">
          <div className="date-range-selector">
            <input
              type="date"
              value={dateRange.desde}
              onChange={(e) => setDateRange({...dateRange, desde: e.target.value})}
            />
            <span>a</span>
            <input
              type="date"
              value={dateRange.hasta}
              onChange={(e) => setDateRange({...dateRange, hasta: e.target.value})}
            />
          </div>
        </div>
      </div>

      <div className="dashboard-grid">
        {/* Estado de la Oportunidad */}
        <div className="dashboard-card">
          <div className="card-header">
            <h3>Estado de la Oportunidad</h3>
            <select className="sequence-selector">
              <option>Todas las secuencias</option>
            </select>
          </div>
          <div className="card-content">
            <div className="metric-value">
              {formatNumber(stats.oportunidades)}
              <span className={`change-indicator ${stats.cambio_oportunidades >= 0 ? 'positive' : 'negative'}`}>
                {stats.cambio_oportunidades >= 0 ? '+' : ''}{stats.cambio_oportunidades?.toFixed(2) || 0}%
              </span>
            </div>
            <div className="chart-container" style={{ position: 'relative' }}>
              <ResponsiveContainer width="100%" height={200}>
                <PieChart>
                  <Pie
                    data={estadoData}
                    cx="50%"
                    cy="50%"
                    innerRadius={60}
                    outerRadius={80}
                    dataKey="value"
                  >
                    {estadoData.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={entry.color} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
              <div className="pie-center-value">
                {formatNumber(stats.oportunidades)}
              </div>
            </div>
            <div className="chart-legend">
              {estadoData.map((item, index) => (
                <div key={index} className="legend-item">
                  <span className="legend-color" style={{ backgroundColor: item.color }}></span>
                  <span className="legend-label">{item.name}</span>
                  <span className="legend-value">{item.value}</span>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Valor de Oportunidad */}
        <div className="dashboard-card">
          <div className="card-header">
            <h3>Valor de Oportunidad</h3>
            <select className="sequence-selector">
              <option>Todas las secuencias</option>
            </select>
          </div>
          <div className="card-content">
            <div className="metric-value">
              {formatCurrency(stats.valor_pipeline || 0)}
              <span className={`change-indicator ${stats.cambio_valor >= 0 ? 'positive' : 'negative'}`}>
                {stats.cambio_valor >= 0 ? '+' : ''}{stats.cambio_valor?.toFixed(2) || 0}%
              </span>
            </div>
            <div className="chart-container">
              <ResponsiveContainer width="100%" height={150}>
                <BarChart data={valorData} layout="vertical">
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis type="number" domain={[0, 'dataMax']} />
                  <YAxis dataKey="name" type="category" width={100} />
                  <Tooltip formatter={(value) => formatCurrency(value)} />
                  <Bar dataKey="value" fill="#3b82f6" />
                </BarChart>
              </ResponsiveContainer>
            </div>
            <div className="metric-subvalue">
              {formatCurrency(stats.valor_pipeline || 0)}
            </div>
          </div>
        </div>

        {/* Tasa de conversión */}
        <div className="dashboard-card">
          <div className="card-header">
            <h3>Tasa de conversión</h3>
            <select className="sequence-selector">
              <option>Todas las secuencias</option>
            </select>
          </div>
          <div className="card-content">
            <div className="metric-value">
              {formatCurrency(stats.ingreso_ganado || 0)}
              <span className={`change-indicator ${stats.cambio_ingreso >= 0 ? 'positive' : 'negative'}`}>
                {stats.cambio_ingreso >= 0 ? '+' : ''}{stats.cambio_ingreso?.toFixed(2) || 0}%
              </span>
            </div>
            <div className="chart-container" style={{ position: 'relative' }}>
              <ResponsiveContainer width="100%" height={200}>
                <PieChart>
                  <Pie
                    data={conversionData}
                    cx="50%"
                    cy="50%"
                    innerRadius={60}
                    outerRadius={80}
                    dataKey="value"
                    startAngle={90}
                    endAngle={-270}
                  >
                    <Cell fill="#3b82f6" />
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
              <div className="pie-center-value">
                {conversionRate}%
              </div>
            </div>
            <div className="metric-subvalue">
              Ingreso ganado: {formatCurrency(stats.ingreso_ganado || 0)}
            </div>
          </div>
        </div>

        {/* Embudo */}
        <div className="dashboard-card wide">
          <div className="card-header">
            <h3>Embudo</h3>
            <select className="sequence-selector">
              <option>Todas las secuencias</option>
            </select>
          </div>
          <div className="card-content">
            <div className="metric-value">
              {formatCurrency(stats.ingreso_ganado || 0)}
              <span className={`change-indicator ${stats.cambio_ingreso >= 0 ? 'positive' : 'negative'}`}>
                {stats.cambio_ingreso >= 0 ? '+' : ''}{stats.cambio_ingreso?.toFixed(2) || 0}%
              </span>
            </div>
            <div className="chart-container">
              <ResponsiveContainer width="100%" height={300}>
                <BarChart data={funnelChartData} layout="vertical">
                  <CartesianGrid strokeDasharray="3 3" />
                  <XAxis type="number" domain={[0, 'dataMax']} />
                  <YAxis dataKey="name" type="category" width={150} />
                  <Tooltip formatter={(value) => formatCurrency(value)} />
                  <Bar dataKey="value" fill="#3b82f6" />
                </BarChart>
              </ResponsiveContainer>
            </div>
          </div>
        </div>

        {/* Distribución por fases */}
        <div className="dashboard-card">
          <div className="card-header">
            <h3>Distribución por fases</h3>
            <select className="sequence-selector">
              <option>Todas las secuencias</option>
            </select>
          </div>
          <div className="card-content">
            <div className="metric-value">
              {formatNumber(phaseDistribution.total)}
              <span className="change-indicator positive">
                +13.4%
              </span>
            </div>
            <div className="chart-container" style={{ position: 'relative' }}>
              <ResponsiveContainer width="100%" height={200}>
                <PieChart>
                  <Pie
                    data={phaseDistribution.distribution}
                    cx="50%"
                    cy="50%"
                    innerRadius={60}
                    outerRadius={80}
                    dataKey="value"
                  >
                    {phaseDistribution.distribution.map((entry, index) => (
                      <Cell key={`cell-${index}`} fill={PIE_COLORS[index % PIE_COLORS.length]} />
                    ))}
                  </Pie>
                  <Tooltip />
                </PieChart>
              </ResponsiveContainer>
              <div className="pie-center-value">
                {phaseDistribution.total}
              </div>
            </div>
            <div className="phase-legend">
              {phaseDistribution.distribution.slice(0, 8).map((item, index) => (
                <div key={index} className="legend-item">
                  <span className="legend-color" style={{ backgroundColor: PIE_COLORS[index % PIE_COLORS.length] }}></span>
                  <span className="legend-label">{item.name}</span>
                  <span className="legend-percentage">SD ({item.percentage}%)</span>
                  <span className="legend-value">- {item.value}</span>
                </div>
              ))}
            </div>
          </div>
        </div>

        {/* Tareas */}
        <div className="dashboard-card">
          <div className="card-header">
            <h3>Tareas</h3>
          </div>
          <div className="card-content">
            <div className="tabs">
              <button className="tab active">Pendiente</button>
              <button className="tab">Fecha de vencimiento (ASC)</button>
              <button className="tab">Jorge Andres</button>
            </div>
            {tasks.length === 0 ? (
              <div className="empty-state">
                <div className="empty-icon">🔍</div>
                <p>No se han encontrado datos</p>
              </div>
            ) : (
              <div className="tasks-list">
                {tasks.map(task => (
                  <div key={task.id} className="task-item">
                    <div className="task-description">{task.descripcion}</div>
                    <div className="task-date">
                      {task.fecha_programada ? new Date(task.fecha_programada).toLocaleDateString('es-ES') : ''}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>

        {/* Acciones manuales */}
        <div className="dashboard-card">
          <div className="card-header">
            <h3>Acciones manuales</h3>
          </div>
          <div className="card-content">
            <div className="manual-actions-grid">
              <div className="action-item">
                <div className="action-label">Teléfono</div>
                <div className="action-value">{manualActions.telefono}+</div>
              </div>
              <div className="action-item">
                <div className="action-label">SMS</div>
                <div className="action-value">{manualActions.sms}+</div>
              </div>
              <div className="action-item">
                <div className="action-label">Total pendiente</div>
                <div className="action-value">{manualActions.total_pendiente}+</div>
              </div>
            </div>
            <a href="#acciones" className="manual-actions-link">
              Ir a Acciones manuales →
            </a>
          </div>
        </div>

        {/* Informe sobre fuentes */}
        <div className="dashboard-card wide">
          <div className="card-header">
            <h3>Informe sobre las fuentes de clientes potenciales</h3>
            <select className="sequence-selector">
              <option>Todas las secuencias</option>
            </select>
          </div>
          <div className="card-content">
            <div className="metric-value">
              {formatNumber(stats?.oportunidades || 0)}
              <span className={`change-indicator ${stats?.cambio_oportunidades >= 0 ? 'positive' : 'negative'}`}>
                {stats?.cambio_oportunidades >= 0 ? '+' : ''}{stats?.cambio_oportunidades?.toFixed(2) || 0}%
              </span>
            </div>
            <div className="table-container">
              <table className="sources-table">
                <thead>
                  <tr>
                    <th>Fuente</th>
                    <th>Total de clientes potenciales</th>
                    <th>Valores totales</th>
                    <th>Abierto</th>
                    <th>Ganado</th>
                    <th>Perdido</th>
                    <th>Abandonado</th>
                    <th>% de ganancia</th>
                  </tr>
                </thead>
                <tbody>
                  {leadSources.data.length === 0 ? (
                    <tr>
                      <td colSpan="8" className="empty-table">No hay datos disponibles</td>
                    </tr>
                  ) : (
                    leadSources.data.map((source, index) => (
                      <tr key={index}>
                        <td>{source.fuente || '-'}</td>
                        <td>{source.total_leads}</td>
                        <td>{formatCurrency(source.valores_totales)}</td>
                        <td>{source.abierto}</td>
                        <td>{source.ganado}</td>
                        <td>{source.perdido}</td>
                        <td>{source.abandonado}</td>
                        <td>{source.porcentaje_ganancia?.toFixed(2) || '0.00'}%</td>
                      </tr>
                    ))
                  )}
                </tbody>
              </table>
              {leadSources.total > 10 && (
                <div className="table-pagination">
                  <button>Previous</button>
                  <button className="active">1</button>
                  <button>2</button>
                  <button>3</button>
                  <button>Next</button>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Informe de Google Analytics */}
        {googleAnalytics && (
          <div className="dashboard-card">
            <div className="card-header">
              <h3>Informe de Google Analytics</h3>
            </div>
            <div className="card-content">
              <div className="analytics-metrics">
                <div className="analytics-item">
                  <div className="analytics-label">Total de clientes</div>
                  <div className="analytics-value">{formatNumber(googleAnalytics.total_clientes * 1000)}</div>
                </div>
                <div className="analytics-item">
                  <div className="analytics-label">Visualizaciones totales de la página</div>
                  <div className="analytics-value">{formatNumber(googleAnalytics.total_page_views * 1000)}</div>
                </div>
                <div className="analytics-item">
                  <div className="analytics-label">Visualizaciones directas</div>
                  <div className="analytics-value">{formatNumber(googleAnalytics.direct_views * 1000)}</div>
                </div>
                <div className="analytics-item">
                  <div className="analytics-label">Visualizaciones pagadas</div>
                  <div className="analytics-value">{formatNumber(googleAnalytics.paid_views * 1000)}</div>
                </div>
                <div className="analytics-item">
                  <div className="analytics-label">Visualizaciones a través de redes sociales</div>
                  <div className="analytics-value">{formatNumber(googleAnalytics.social_views * 1000)}</div>
                </div>
                <div className="analytics-item">
                  <div className="analytics-label">Visualizaciones orgánicas</div>
                  <div className="analytics-value">{formatNumber(googleAnalytics.organic_views * 1000)}</div>
                </div>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  )
}

export default Dashboard
