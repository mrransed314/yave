import axios from 'axios'

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

export const authApi = {
  checkEmail: async (email) => {
    const response = await axios.post(`${API_URL}/auth/check-email`, {
      email,
    })
    return response.data
  },

  loginEmail: async (email, password) => {
    const response = await axios.post(`${API_URL}/auth/login-email`, {
      email,
      password,
    })
    return response.data
  },

  loginGoogle: async (token) => {
    const response = await axios.post(`${API_URL}/auth/google`, {
      token,
    })
    return response.data
  },

  getCurrentUser: async () => {
    const token = localStorage.getItem('token')
    if (!token) return null
    
    try {
      const response = await axios.get(`${API_URL}/auth/me`, {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      })
      return response.data
    } catch (error) {
      return null
    }
  },

  changePassword: async (currentPassword, newPassword) => {
    const token = localStorage.getItem('token')
    const response = await axios.post(
      `${API_URL}/auth/change-password`,
      {
        current_password: currentPassword,
        new_password: newPassword,
      },
      {
        headers: {
          Authorization: `Bearer ${token}`,
        },
      }
    )
    return response.data
  },

  logout: () => {
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    localStorage.removeItem('userRole')
    window.location.href = '/login'
  },
}
