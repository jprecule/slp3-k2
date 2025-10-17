import React from 'react'
import { Link, useLocation } from 'react-router-dom'
import { 
  X,
  BarChart3, 
  Building2, 
  Users, 
  Shield, 
  Target, 
  FileText, 
  Folder, 
  Mail, 
  Settings,
  Layout,
  Image
} from 'lucide-react'

interface SidebarProps {
  isOpen: boolean
  onClose: () => void
}

function Sidebar({ isOpen, onClose }: SidebarProps) {
  const location = useLocation()

  const menuItems = [
    {
      title: 'Dashboard',
      icon: BarChart3,
      path: '/dashboard',
      description: 'Panel principal',
      color: 'text-blue-600'
    },
    {
      title: 'Empresas',
      icon: Building2,
      path: '/companies',
      description: 'Gestión de empresas',
      color: 'text-blue-600'
    },
    {
      title: 'Usuarios',
      icon: Users,
      path: '/users',
      description: 'Gestión de usuarios',
      color: 'text-blue-600'
    },
    {
      title: 'Roles',
      icon: Shield,
      path: '/roles',
      description: 'Gestión de roles y permisos',
      color: 'text-blue-600'
    },
    {
      title: 'Campañas',
      icon: Target,
      path: '/campaigns',
      description: 'Gestión de campañas',
      color: 'text-green-600'
    },
    {
      title: 'Landing Pages',
      icon: FileText,
      path: '/landings',
      description: 'Crear y gestionar landings',
      color: 'text-blue-600'
    },
    {
      title: 'Assets',
      icon: Image,
      path: '/assets',
      description: 'Gestión de archivos multimedia',
      color: 'text-orange-600'
    },
    {
      title: 'Plantillas HTML5',
      icon: Layout,
      path: '/templates',
      description: 'Plantillas reutilizables',
      color: 'text-purple-600'
    },
    {
      title: 'Leads',
      icon: Target,
      path: '/leads',
      description: 'Captura y gestión de leads',
      color: 'text-green-600'
    },
    {
      title: 'Emails',
      icon: Mail,
      path: '/emails',
      description: 'Sistema de emails',
      color: 'text-blue-600'
    },
    {
      title: 'Reportes',
      icon: BarChart3,
      path: '/reports',
      description: 'Analytics y reportes',
      color: 'text-blue-600'
    },
    {
      title: 'Configuración',
      icon: Settings,
      path: '/settings',
      description: 'Configuración del sistema',
      color: 'text-gray-600'
    }
  ]

  const isActive = (path: string) => {
    return location.pathname === path
  }

  return (
    <>
      {/* Overlay para móvil */}
      {isOpen && (
        <div 
          className="fixed inset-0 bg-black bg-opacity-50 z-40 lg:hidden"
          onClick={onClose}
        />
      )}

      {/* Sidebar */}
      <div className={`
        fixed top-0 left-0 h-full bg-white shadow-lg z-50 transform transition-transform duration-300 ease-in-out
        ${isOpen ? 'translate-x-0' : '-translate-x-full'}
        lg:translate-x-0 lg:static lg:shadow-none
        w-64
      `}>
        {/* Header */}
        <div className="p-6 border-b border-gray-200">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-xl font-bold text-gray-900">
                Sistema LP3
              </h1>
              <p className="text-sm text-gray-500">
                v.K2-0.1
              </p>
            </div>
            <button
              onClick={onClose}
              className="lg:hidden p-2 rounded-lg hover:bg-gray-100"
            >
              <X className="w-5 h-5" />
            </button>
          </div>
        </div>

        {/* Navigation */}
        <nav className="flex-1 overflow-y-auto py-4">
          <div className="px-4 space-y-2">
            {menuItems.map((item) => (
              <Link
                key={item.path}
                to={item.path}
                onClick={onClose}
                className={`
                  flex items-center px-4 py-3 rounded-lg transition-colors duration-200
                  ${isActive(item.path) 
                    ? 'bg-blue-50 text-blue-700 border-r-2 border-blue-700' 
                    : 'text-gray-700 hover:bg-gray-50 hover:text-gray-900'
                  }
                `}
              >
                <item.icon className={`w-5 h-5 mr-3 ${item.color}`} />
                <div className="flex-1">
                  <div className="font-medium">{item.title}</div>
                  <div className="text-xs text-gray-500">{item.description}</div>
                </div>
                {isActive(item.path) && (
                  <div className="w-2 h-2 bg-blue-700 rounded-full"></div>
                )}
              </Link>
            ))}
          </div>
        </nav>

        {/* Footer */}
        <div className="p-4 border-t border-gray-200">
          <div className="text-xs text-gray-500 text-center">
            <p>Sistema LP3 v.K2-0.1</p>
            <p>Desarrollado con ❤️ usando K2</p>
          </div>
        </div>
      </div>
    </>
  )
}

export default Sidebar
