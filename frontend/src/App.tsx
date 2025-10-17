import React from 'react'
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom'
import LoginPage from './pages/LoginPage'
import Layout from './components/Layout'
import DashboardPage from './pages/DashboardPage'
import CompaniesPage from './pages/CompaniesPage'
import UsersPage from './pages/UsersPage'
import RolesPage from './pages/RolesPage'
import CampaignsPage from './pages/CampaignsPage'
import AssetsPage from './pages/AssetsPage'
import EmailsPage from './pages/EmailsPage'
import ReportsPage from './pages/ReportsPage'
import LandingsPage from './pages/LandingsPage'
import LeadsPage from './pages/LeadsPage'
import TemplatesPage from './pages/TemplatesPage'

function App() {
  return (
    <Router>
      <Routes>
        <Route path="/login" element={<LoginPage />} />
        <Route path="/" element={<Layout />}>
          <Route index element={<Navigate to="/dashboard" replace />} />
          <Route path="dashboard" element={<DashboardPage />} />
          <Route path="companies" element={<CompaniesPage />} />
          <Route path="users" element={<UsersPage />} />
          <Route path="roles" element={<RolesPage />} />
          <Route path="campaigns" element={<CampaignsPage />} />
          <Route path="landings" element={<LandingsPage />} />
          <Route path="assets" element={<AssetsPage />} />
          <Route path="templates" element={<TemplatesPage />} />
          <Route path="leads" element={<LeadsPage />} />
          <Route path="emails" element={<EmailsPage />} />
          <Route path="reports" element={<ReportsPage />} />
          <Route path="settings" element={<div className="p-6"><h2 className="text-2xl font-bold text-gray-900 mb-4">Configuración</h2><p className="text-gray-600">Configuración del sistema</p></div>} />
        </Route>
      </Routes>
    </Router>
  )
}

export default App
