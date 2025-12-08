import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import './index.css'
import { GoogleOAuthProvider } from '@react-oauth/google'

const clientId = import.meta.env.VITE_GOOGLE_CLIENT_ID

const Root = () => {
  // Si no hay clientId configurado, renderizamos la app sin Google OAuth
  if (!clientId) {
    console.warn('VITE_GOOGLE_CLIENT_ID no está configurado. El login con Google estará deshabilitado.')
    return (
      <React.StrictMode>
        <App />
      </React.StrictMode>
    )
  }

  return (
    <React.StrictMode>
      <GoogleOAuthProvider clientId={clientId}>
        <App />
      </GoogleOAuthProvider>
    </React.StrictMode>
  )
}

ReactDOM.createRoot(document.getElementById('root')).render(<Root />)

