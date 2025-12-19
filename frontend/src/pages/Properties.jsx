import { useState, useEffect } from 'react'
import { propertiesApi } from '../services/api'
import './Properties.css'

const Properties = () => {
  const [properties, setProperties] = useState([])
  const [loading, setLoading] = useState(true)
  const [showForm, setShowForm] = useState(false)
  const [editingProperty, setEditingProperty] = useState(null)
  const [formData, setFormData] = useState({
    nombre: '',
    tipo: '',
    direccion: '',
    precio: '',
    area: '',
    habitaciones: '',
    banos: '',
    descripcion: '',
    activa: true,
    imagenes: []
  })

  useEffect(() => {
    loadProperties()
  }, [])

  const loadProperties = async () => {
    try {
      const res = await propertiesApi.getAll()
      setProperties(res.data)
    } catch (error) {
      console.error('Error cargando propiedades:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleSubmit = async (e) => {
    e.preventDefault()
    try {
      const data = {
        ...formData,
        precio: formData.precio ? parseFloat(formData.precio) : null,
        area: formData.area ? parseFloat(formData.area) : null,
        habitaciones: formData.habitaciones ? parseInt(formData.habitaciones) : null,
        banos: formData.banos ? parseInt(formData.banos) : null,
        imagenes: formData.imagenes.filter(img => img.trim() !== '')
      }
      
      if (editingProperty) {
        await propertiesApi.update(editingProperty.id, data)
      } else {
        await propertiesApi.create(data)
      }
      
      setShowForm(false)
      setEditingProperty(null)
      resetForm()
      loadProperties()
    } catch (error) {
      console.error('Error guardando propiedad:', error)
      alert(error.response?.data?.detail || 'Error al guardar la propiedad')
    }
  }

  const handleEdit = (property) => {
    setEditingProperty(property)
    setFormData({
      nombre: property.nombre || '',
      tipo: property.tipo || '',
      direccion: property.direccion || '',
      precio: property.precio || '',
      area: property.area || '',
      habitaciones: property.habitaciones || '',
      banos: property.banos || '',
      descripcion: property.descripcion || '',
      activa: property.activa !== undefined ? property.activa : true,
      imagenes: property.imagenes || []
    })
    setShowForm(true)
  }

  const handleDelete = async (id) => {
    if (window.confirm('¿Estás seguro de eliminar esta propiedad?')) {
      try {
        await propertiesApi.delete(id)
        loadProperties()
      } catch (error) {
        console.error('Error eliminando propiedad:', error)
        alert('Error al eliminar la propiedad')
      }
    }
  }

  const toggleProperty = async (id, currentStatus) => {
    try {
      await propertiesApi.update(id, { activa: !currentStatus })
      loadProperties()
    } catch (error) {
      console.error('Error actualizando propiedad:', error)
    }
  }

  const resetForm = () => {
    setFormData({
      nombre: '',
      tipo: '',
      direccion: '',
      precio: '',
      area: '',
      habitaciones: '',
      banos: '',
      descripcion: '',
      activa: true,
      imagenes: []
    })
  }

  const addImageUrl = () => {
    setFormData({
      ...formData,
      imagenes: [...formData.imagenes, '']
    })
  }

  const updateImageUrl = (index, url) => {
    const newImages = [...formData.imagenes]
    newImages[index] = url
    setFormData({...formData, imagenes: newImages})
  }

  const removeImageUrl = (index) => {
    const newImages = formData.imagenes.filter((_, i) => i !== index)
    setFormData({...formData, imagenes: newImages})
  }

  if (loading) {
    return <div className="properties-loading">Cargando...</div>
  }

  return (
    <div className="properties">
      <div className="properties-header">
        <h1>Propiedades</h1>
        <button className="btn-primary" onClick={() => {
          resetForm()
          setEditingProperty(null)
          setShowForm(true)
        }}>
          + Nueva Propiedad
        </button>
      </div>

      {showForm && (
        <div className="modal-overlay" onClick={() => {
          setShowForm(false)
          setEditingProperty(null)
          resetForm()
        }}>
          <div className="modal-content large" onClick={(e) => e.stopPropagation()}>
            <h2>{editingProperty ? 'Editar Propiedad' : 'Nueva Propiedad'}</h2>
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
                  <label>Tipo</label>
                  <select
                    value={formData.tipo}
                    onChange={(e) => setFormData({...formData, tipo: e.target.value})}
                  >
                    <option value="">Seleccionar</option>
                    <option value="Apartamento">Apartamento</option>
                    <option value="Casa">Casa</option>
                    <option value="Local">Local</option>
                    <option value="Oficina">Oficina</option>
                    <option value="Lote">Lote</option>
                  </select>
                </div>
              </div>

              <div className="form-group">
                <label>Dirección</label>
                <input
                  type="text"
                  value={formData.direccion}
                  onChange={(e) => setFormData({...formData, direccion: e.target.value})}
                />
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label>Precio</label>
                  <input
                    type="number"
                    value={formData.precio}
                    onChange={(e) => setFormData({...formData, precio: e.target.value})}
                    min="0"
                    step="1000"
                  />
                </div>
                <div className="form-group">
                  <label>Área (m²)</label>
                  <input
                    type="number"
                    value={formData.area}
                    onChange={(e) => setFormData({...formData, area: e.target.value})}
                    min="0"
                    step="0.1"
                  />
                </div>
              </div>

              <div className="form-row">
                <div className="form-group">
                  <label>Habitaciones</label>
                  <input
                    type="number"
                    value={formData.habitaciones}
                    onChange={(e) => setFormData({...formData, habitaciones: e.target.value})}
                    min="0"
                  />
                </div>
                <div className="form-group">
                  <label>Baños</label>
                  <input
                    type="number"
                    value={formData.banos}
                    onChange={(e) => setFormData({...formData, banos: e.target.value})}
                    min="0"
                  />
                </div>
              </div>

              <div className="form-group">
                <label>Descripción</label>
                <textarea
                  value={formData.descripcion}
                  onChange={(e) => setFormData({...formData, descripcion: e.target.value})}
                  rows="4"
                />
              </div>

              <div className="form-group">
                <label>Imágenes (URLs)</label>
                {formData.imagenes.map((img, index) => (
                  <div key={index} className="image-url-input">
                    <input
                      type="url"
                      value={img}
                      onChange={(e) => updateImageUrl(index, e.target.value)}
                      placeholder="https://ejemplo.com/imagen.jpg"
                    />
                    <button type="button" onClick={() => removeImageUrl(index)}>×</button>
                  </div>
                ))}
                <button type="button" className="btn-secondary" onClick={addImageUrl}>
                  + Agregar URL de imagen
                </button>
              </div>

              <div className="form-group">
                <label>
                  <input
                    type="checkbox"
                    checked={formData.activa}
                    onChange={(e) => setFormData({...formData, activa: e.target.checked})}
                  />
                  Propiedad activa
                </label>
              </div>

              <div className="form-actions">
                <button type="button" className="btn-secondary" onClick={() => {
                  setShowForm(false)
                  setEditingProperty(null)
                  resetForm()
                }}>
                  Cancelar
                </button>
                <button type="submit" className="btn-primary">
                  {editingProperty ? 'Actualizar' : 'Crear'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      <div className="properties-grid">
        {properties.length === 0 ? (
          <div className="empty-state">
            <p>No hay propiedades registradas</p>
          </div>
        ) : (
          properties.map(property => (
            <div key={property.id} className="property-card">
              <div className="property-image">
                {property.imagenes && property.imagenes.length > 0 ? (
                  <img src={property.imagenes[0]} alt={property.nombre} />
                ) : (
                  <div className="property-placeholder">🏠</div>
                )}
                <div className="property-status-badge">
                  {property.activa ? '✅ Activa' : '❌ Inactiva'}
                </div>
              </div>
              <div className="property-content">
                <h3>{property.nombre}</h3>
                <p className="property-type">{property.tipo || 'Sin tipo'}</p>
                {property.precio && (
                  <p className="property-price">
                    ${property.precio.toLocaleString()}
                  </p>
                )}
                {property.direccion && (
                  <p className="property-address">{property.direccion}</p>
                )}
                <div className="property-details">
                  {property.habitaciones && (
                    <span>🛏️ {property.habitaciones} hab</span>
                  )}
                  {property.banos && (
                    <span>🚿 {property.banos} baños</span>
                  )}
                  {property.area && (
                    <span>📐 {property.area} m²</span>
                  )}
                </div>
                <div className="property-actions">
                  <button
                    className="btn-action btn-edit"
                    onClick={() => handleEdit(property)}
                  >
                    Editar
                  </button>
                  <button
                    className={`toggle-btn ${property.activa ? 'active' : 'inactive'}`}
                    onClick={() => toggleProperty(property.id, property.activa)}
                  >
                    {property.activa ? 'Desactivar' : 'Activar'}
                  </button>
                  <button
                    className="btn-action btn-delete"
                    onClick={() => handleDelete(property.id)}
                  >
                    Eliminar
                  </button>
                </div>
              </div>
            </div>
          ))
        )}
      </div>
    </div>
  )
}

export default Properties
