import { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { authApi } from '../services/auth'
import './Login.css'

const Login = ({ onLogin }) => {
  const navigate = useNavigate()
  const [step, setStep] = useState(1) // 1: email, 2: password
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const handleEmailSubmit = async (e) => {
    e.preventDefault()
    if (!email) {
      setError('Ingresa tu correo electrónico.')
      return
    }
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/
    if (!emailRegex.test(email)) {
      setError('El formato del correo no es válido.')
      return
    }
    
    setLoading(true)
    setError('')
    
    try {
      // Verificar si el email existe en el backend
      await authApi.checkEmail(email)
      setError('')
      setStep(2)
    } catch (err) {
      if (err.response?.status === 404) {
        setError('El correo ingresado no está registrado.')
      } else {
        setError(err.response?.data?.detail || 'Error al verificar el correo')
      }
    } finally {
      setLoading(false)
    }
  }

  const handlePasswordSubmit = async (e) => {
    e.preventDefault()
    if (!password) {
      setError('Por favor ingresa tu contraseña')
      return
    }
    
    setLoading(true)
    setError('')
    
    try {
      const response = await authApi.loginEmail(email, password)
      // Guardar token primero
      localStorage.setItem('token', response.access_token)
      // Luego obtener el usuario
      const user = await authApi.getCurrentUser()
      if (user) {
        onLogin(response.access_token, user)
      } else {
        // Si no se puede obtener el usuario, usar los datos del token
        setError('Error al obtener información del usuario')
        setLoading(false)
      }
    } catch (err) {
      setError(err.response?.data?.detail || 'Error al iniciar sesión')
      setLoading(false)
    }
  }

  const handleGoogleLogin = async () => {
    setLoading(true)
    setError('')
    
    try {
      // Usar Google OAuth si está disponible
      if (window.google && window.google.accounts) {
        window.google.accounts.id.initialize({
          client_id: import.meta.env.VITE_GOOGLE_CLIENT_ID,
          callback: async (response) => {
            try {
              const result = await authApi.loginGoogle(response.credential)
              localStorage.setItem('token', result.access_token)
              if (result.user) {
                localStorage.setItem('user', JSON.stringify(result.user))
                localStorage.setItem('userRole', result.user.rol || 'asesor')
                onLogin(result.access_token, result.user)
              }
            } catch (err) {
              setError(err.response?.data?.detail || 'Error al iniciar sesión con Google')
              setLoading(false)
            }
          }
        })
        window.google.accounts.id.prompt()
      } else {
        setError('Google OAuth no está disponible. Por favor usa email y contraseña.')
      }
    } catch (err) {
      setError('Error al iniciar sesión con Google')
      setLoading(false)
    }
  }

  return (
    <div className="login-container">
      <button className="close-btn" onClick={() => navigate('/')}>
        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
          <line x1="18" y1="6" x2="6" y2="18"></line>
          <line x1="6" y1="6" x2="18" y2="18"></line>
        </svg>
      </button>

      <div className="login-content">
        <div className="logo-container">
          <div className="logo">YAVE</div>
        </div>
        <h1 className="login-title">Inicia sesión en YAVE</h1>
        <p className="login-subtitle">
          Si tienes acceso a YAVE, puedes ingresar tu correo o iniciar sesión con tu cuenta de Google.
        </p>

        {step === 1 ? (
          <>
            <button className="google-btn" onClick={handleGoogleLogin} disabled={loading}>
              {loading ? (
                <div className="spinner"></div>
              ) : (
                <>
                  <svg className="google-icon" viewBox="0 0 24 24" width="20" height="20">
                    <path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/>
                    <path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/>
                    <path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/>
                    <path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/>
                  </svg>
                  <span>Continuar con Google</span>
                </>
              )}
            </button>

            <div className="divider">
              <span>o</span>
            </div>

            <form onSubmit={handleEmailSubmit} className="login-form">
              <label className="input-label">Correo electrónico</label>
              <div className="input-group">
                <input
                  type="email"
                  value={email}
                  onChange={(e) => setEmail(e.target.value)}
                  placeholder="tunombre@empresa.com"
                  className="email-input"
                  autoFocus
                />
                <button type="submit" className="submit-arrow-btn" disabled={loading || !email}>
                  {loading ? (
                    <div className="spinner"></div>
                  ) : (
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                      <line x1="5" y1="12" x2="19" y2="12"></line>
                      <polyline points="12 5 19 12 12 19"></polyline>
                    </svg>
                  )}
                </button>
              </div>
              {error && <div className="error-message">{error}</div>}
              <a href="#forgot" className="forgot-password">Olvidé mi contraseña</a>
            </form>
          </>
        ) : (
          <form onSubmit={handlePasswordSubmit} className="login-form">
            <h2 className="password-title">Ingresa tu contraseña</h2>
            <p className="password-subtitle">Para continuar con tu cuenta de YAVE</p>
            <p className="current-email">
              Estás iniciando sesión como: <strong>{email}</strong>
              <a href="#" onClick={(e) => {
                e.preventDefault()
                setStep(1)
                setPassword('')
                setError('')
              }} className="change-email">Cambiar correo</a>
            </p>
            <label className="input-label">Contraseña</label>
            <div className="input-group">
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Ingresa tu contraseña"
                className="email-input"
                autoFocus
              />
              <button type="submit" className="submit-arrow-btn" disabled={loading || !password}>
                {loading ? (
                  <div className="spinner"></div>
                ) : (
                  <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <line x1="5" y1="12" x2="19" y2="12"></line>
                    <polyline points="12 5 19 12 12 19"></polyline>
                  </svg>
                )}
              </button>
            </div>
            {error && <div className="error-message">{error}</div>}
            <button type="submit" className="login-btn" disabled={loading || !password}>
              {loading ? 'Iniciando sesión...' : 'Iniciar sesión'}
            </button>
            <a href="#forgot" className="forgot-password">Olvidé mi contraseña</a>
          </form>
        )}

      </div>

      <div className="login-footer">
        <div className="footer-left">
          <span className="brand-icon">🏠</span>
          <span className="brand-name">YAVE</span>
        </div>
        <div className="footer-right">
          <span>curated by</span>
          <span className="mobbin-logo">Mobbin</span>
        </div>
      </div>
    </div>
  )
}

export default Login
