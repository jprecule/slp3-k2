import React, { useState } from 'react'
import { useForm } from 'react-hook-form'
import { useNavigate, Navigate } from 'react-router-dom'
import { Eye, EyeOff, Mail, Lock, Zap, Building2, Users, Shield } from 'lucide-react'
import toast from 'react-hot-toast'

interface LoginForm {
  email: string
  password: string
}

const LoginPage: React.FC = () => {
  const navigate = useNavigate()
  const [showPassword, setShowPassword] = useState(false)
  const [rememberMe, setRememberMe] = useState(false)
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const {
    register,
    handleSubmit,
    formState: { errors },
  } = useForm<LoginForm>()

  const onSubmit = async (data: LoginForm) => {
    try {
      setIsLoading(true)
      setError(null)
      
      console.log('🚀 Enviando formulario de login:', data.email)
      
      const response = await fetch('http://localhost:8000/auth/login', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify(data),
      })

      if (response.ok) {
        const result = await response.json()
        
        // Guardar token y usuario
        localStorage.setItem('auth_token', result.access_token)
        localStorage.setItem('user', JSON.stringify(result.user))
        
        // Si recordarme está marcado, guardar en localStorage
        if (rememberMe) {
          localStorage.setItem('rememberMe', 'true')
          localStorage.setItem('rememberedEmail', data.email)
        } else {
          localStorage.removeItem('rememberMe')
          localStorage.removeItem('rememberedEmail')
        }
        
        toast.success('¡Bienvenido!')
        console.log('✅ Login exitoso, navegando a dashboard')
        navigate('/dashboard')
      } else {
        const errorData = await response.json()
        throw new Error(errorData.detail || 'Error al iniciar sesión')
      }
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Error al iniciar sesión'
      setError(errorMessage)
      toast.error(errorMessage)
      console.error('❌ Error en login:', errorMessage)
    } finally {
      setIsLoading(false)
    }
  }

  // Verificar si ya está autenticado
  const token = localStorage.getItem('auth_token')
  if (token) {
    return <Navigate to="/dashboard" />
  }

  // Cargar email recordado si existe
  React.useEffect(() => {
    const rememberedEmail = localStorage.getItem('rememberedEmail')
    const isRemembered = localStorage.getItem('rememberMe')
    
    if (rememberedEmail && isRemembered === 'true') {
      setRememberMe(true)
      // Pre-llenar el campo email
      const emailInput = document.querySelector('input[name="email"]') as HTMLInputElement
      if (emailInput) {
        emailInput.value = rememberedEmail
      }
    }
  }, [])

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-blue-100 flex items-center justify-center p-4">
      <div className="w-full max-w-6xl grid lg:grid-cols-2 gap-8 items-center">
        
        {/* Left Side - Branding & Features */}
        <div className="hidden lg:block space-y-8 px-8">
          <div className="space-y-6">
            <div className="flex items-center space-x-3">
              <div className="w-12 h-12 bg-gradient-to-r from-blue-600 to-blue-700 rounded-2xl flex items-center justify-center shadow-lg">
                <Zap className="w-6 h-6 text-white" />
              </div>
              <div>
                <h1 className="text-3xl font-bold text-gray-900">SLP3</h1>
                <p className="text-gray-600">Sistema de Landing Pages</p>
              </div>
            </div>
            
            <div className="space-y-4">
              <h2 className="text-2xl font-bold text-gray-900">
                Gestiona tus campañas con elegancia
              </h2>
              <p className="text-lg text-gray-600">
                Plataforma profesional para la gestión integral de landing pages, leads y campañas de marketing.
              </p>
            </div>
          </div>

          {/* Features Grid */}
          <div className="grid grid-cols-1 gap-4">
            <div className="flex items-center space-x-4 p-4 bg-white/70 backdrop-blur-sm rounded-2xl border border-white/20 shadow-lg">
              <div className="w-10 h-10 bg-blue-100 rounded-xl flex items-center justify-center">
                <Building2 className="w-5 h-5 text-blue-600" />
              </div>
              <div>
                <h3 className="font-semibold text-gray-900">Multi-empresa</h3>
                <p className="text-sm text-gray-600">Gestión centralizada para múltiples organizaciones</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-4 p-4 bg-white/70 backdrop-blur-sm rounded-2xl border border-white/20 shadow-lg">
              <div className="w-10 h-10 bg-green-100 rounded-xl flex items-center justify-center">
                <Users className="w-5 h-5 text-green-600" />
              </div>
              <div>
                <h3 className="font-semibold text-gray-900">Gestión de Leads</h3>
                <p className="text-sm text-gray-600">Captura y seguimiento automatizado de prospectos</p>
              </div>
            </div>
            
            <div className="flex items-center space-x-4 p-4 bg-white/70 backdrop-blur-sm rounded-2xl border border-white/20 shadow-lg">
              <div className="w-10 h-10 bg-purple-100 rounded-xl flex items-center justify-center">
                <Shield className="w-5 h-5 text-purple-600" />
              </div>
              <div>
                <h3 className="font-semibold text-gray-900">Seguridad Avanzada</h3>
                <p className="text-sm text-gray-600">Control de accesos y roles por empresa</p>
              </div>
            </div>
          </div>
        </div>

        {/* Right Side - Login Form */}
        <div className="w-full max-w-md mx-auto lg:max-w-none">
          <div className="bg-white/80 backdrop-blur-xl rounded-3xl shadow-2xl border border-white/20 p-8 space-y-8">
            {/* Header */}
            <div className="text-center space-y-2">
              <div className="w-16 h-16 bg-gradient-to-r from-blue-600 to-blue-700 rounded-2xl flex items-center justify-center mx-auto shadow-lg">
                <Zap className="w-8 h-8 text-white" />
              </div>
              <h2 className="text-2xl font-bold text-gray-900">Bienvenido de vuelta</h2>
              <p className="text-gray-600">Inicia sesión para acceder a tu panel administrativo</p>
            </div>

            <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
              {error && (
                <div className="bg-red-50/80 backdrop-blur border border-red-200 rounded-2xl p-4">
                  <p className="text-sm text-red-600 text-center">{error}</p>
                </div>
              )}

              {/* Email Field */}
              <div className="space-y-2">
                <label className="block text-sm font-semibold text-gray-700">
                  Correo Electrónico
                </label>
                <div className="relative">
                  <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                    <Mail className="w-5 h-5 text-gray-400" />
                  </div>
                  <input
                    type="email"
                    placeholder="tu@empresa.com"
                    className={`w-full pl-12 pr-4 py-4 bg-white/70 border-2 rounded-2xl focus:ring-4 focus:ring-blue-100 transition-all duration-300 text-gray-900 placeholder-gray-500 ${
                      errors.email 
                        ? 'border-red-300 focus:border-red-500' 
                        : 'border-gray-200 focus:border-blue-500'
                    }`}
                    {...register('email', {
                      required: 'El correo es requerido',
                      pattern: {
                        value: /^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i,
                        message: 'Correo inválido',
                      },
                    })}
                  />
                </div>
                {errors.email && (
                  <p className="text-sm text-red-600 flex items-center mt-1">
                    <span className="w-2 h-2 bg-red-500 rounded-full mr-2"></span>
                    {errors.email.message}
                  </p>
                )}
              </div>

              {/* Password Field */}
              <div className="space-y-2">
                <label className="block text-sm font-semibold text-gray-700">
                  Contraseña
                </label>
                <div className="relative">
                  <div className="absolute inset-y-0 left-0 pl-4 flex items-center pointer-events-none">
                    <Lock className="w-5 h-5 text-gray-400" />
                  </div>
                  <input
                    type={showPassword ? 'text' : 'password'}
                    placeholder="••••••••"
                    className={`w-full pl-12 pr-12 py-4 bg-white/70 border-2 rounded-2xl focus:ring-4 focus:ring-blue-100 transition-all duration-300 text-gray-900 placeholder-gray-500 ${
                      errors.password 
                        ? 'border-red-300 focus:border-red-500' 
                        : 'border-gray-200 focus:border-blue-500'
                    }`}
                    {...register('password', {
                      required: 'La contraseña es requerida',
                      minLength: {
                        value: 6,
                        message: 'La contraseña debe tener al menos 6 caracteres',
                      },
                    })}
                  />
                  <button
                    type="button"
                    className="absolute inset-y-0 right-0 pr-4 flex items-center text-gray-400 hover:text-gray-600 transition-colors"
                    onClick={() => setShowPassword(!showPassword)}
                  >
                    {showPassword ? <EyeOff className="w-5 h-5" /> : <Eye className="w-5 h-5" />}
                  </button>
                </div>
                {errors.password && (
                  <p className="text-sm text-red-600 flex items-center mt-1">
                    <span className="w-2 h-2 bg-red-500 rounded-full mr-2"></span>
                    {errors.password.message}
                  </p>
                )}
              </div>

              {/* Remember Me & Forgot Password */}
              <div className="flex items-center justify-between pt-2">
                <label className="flex items-center space-x-3 cursor-pointer group">
                  <div className="relative">
                    <input
                      type="checkbox"
                      id="remember"
                      checked={rememberMe}
                      onChange={(e) => setRememberMe(e.target.checked)}
                      className="absolute opacity-0 w-5 h-5"
                    />
                    <div className={`w-5 h-5 rounded-lg border-2 transition-all duration-300 flex items-center justify-center ${
                      rememberMe 
                        ? "bg-blue-600 border-blue-600 shadow-lg shadow-blue-600/25" 
                        : "bg-white/70 border-gray-300 group-hover:border-blue-400 group-hover:bg-blue-50/50"
                    }`}>
                      {rememberMe && (
                        <svg className="w-3 h-3 text-white" fill="currentColor" viewBox="0 0 20 20">
                          <path fillRule="evenodd" d="M16.707 5.293a1 1 0 010 1.414l-8 8a1 1 0 01-1.414 0l-4-4a1 1 0 011.414-1.414L8 12.586l7.293-7.293a1 1 0 011.414 0z" clipRule="evenodd" />
                        </svg>
                      )}
                    </div>
                  </div>
                  <span className="text-sm font-medium text-gray-700 group-hover:text-gray-900 transition-colors">
                    Recordarme
                  </span>
                </label>
                <a href="#" className="text-sm font-medium text-blue-600 hover:text-blue-700 transition-colors">
                  ¿Olvidaste tu contraseña?
                </a>
              </div>

              <button
                type="submit"
                disabled={isLoading}
                className="w-full bg-gradient-to-r from-blue-600 to-blue-700 text-white hover:from-blue-700 hover:to-blue-800 disabled:from-gray-400 disabled:to-gray-500 font-semibold rounded-2xl py-4 px-6 transition-all duration-300 shadow-lg hover:shadow-xl transform hover:-translate-y-1 disabled:transform-none disabled:hover:shadow-lg focus:ring-4 focus:ring-blue-100"
              >
                {isLoading ? (
                  <div className="flex items-center justify-center space-x-3">
                    <div className="w-5 h-5 border-2 border-current border-t-transparent rounded-full animate-spin" />
                    <span>Iniciando sesión...</span>
                  </div>
                ) : (
                  <span className="flex items-center justify-center space-x-2">
                    <span>Iniciar Sesión</span>
                    <Zap className="w-4 h-4" />
                  </span>
                )}
              </button>
            </form>

            {/* Footer Links */}
            <div className="text-center space-y-4">
              <div className="flex items-center justify-center space-x-4 text-sm text-gray-500">
                <span>¿No tienes cuenta?</span>
                <a href="#" className="font-semibold text-blue-600 hover:text-blue-700 transition-colors">
                  Contacta al administrador
                </a>
              </div>
            </div>

            {/* Demo Credentials - Elegant Design */}
            <div className="bg-gradient-to-r from-blue-50 to-indigo-50 rounded-2xl p-6 border border-blue-100">
              <div className="text-center mb-4">
                <div className="inline-flex items-center space-x-2 bg-blue-100 text-blue-800 px-3 py-1 rounded-full text-sm font-medium">
                  <Shield className="w-4 h-4" />
                  <span>Credenciales de Demo</span>
                </div>
              </div>
              
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-sm">
                <div className="bg-white/70 backdrop-blur rounded-xl p-3 border border-white/50">
                  <div className="font-semibold text-gray-900">Super Admin</div>
                  <div className="text-blue-600 font-mono text-xs mt-1">admin@rioancho.cl</div>
                  <div className="text-gray-600 font-mono text-xs">admin123</div>
                </div>
                
                <div className="bg-white/70 backdrop-blur rounded-xl p-3 border border-white/50">
                  <div className="font-semibold text-gray-900">Admin Sistema</div>
                  <div className="text-blue-600 font-mono text-xs mt-1">admin@slp3.com</div>
                  <div className="text-gray-600 font-mono text-xs">admin123</div>
                </div>
                
                <div className="bg-white/70 backdrop-blur rounded-xl p-3 border border-white/50">
                  <div className="font-semibold text-gray-900">Campaign Manager</div>
                  <div className="text-blue-600 font-mono text-xs mt-1">maria.rodriguez@techcorp.cl</div>
                  <div className="text-gray-600 font-mono text-xs">manager123</div>
                </div>
                
                <div className="bg-white/70 backdrop-blur rounded-xl p-3 border border-white/50">
                  <div className="font-semibold text-gray-900">Diseñador</div>
                  <div className="text-blue-600 font-mono text-xs mt-1">carlos.lopez@creativos.cl</div>
                  <div className="text-gray-600 font-mono text-xs">designer123</div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default LoginPage