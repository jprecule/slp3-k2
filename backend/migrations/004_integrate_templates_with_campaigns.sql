-- Migración 004: Integrar plantillas con campañas, landing pages, assets y leads
-- Fecha: 2025-01-16
-- Descripción: Agregar relaciones entre templates y el resto del sistema SLP3-K2

-- Agregar relaciones a templates
ALTER TABLE templates ADD COLUMN IF NOT EXISTS campaign_id UUID REFERENCES campaigns(id);
ALTER TABLE templates ADD COLUMN IF NOT EXISTS landing_id UUID REFERENCES landings(id);

-- Agregar relación a template_variables
ALTER TABLE template_variables ADD COLUMN IF NOT EXISTS asset_id UUID REFERENCES assets(id);

-- Agregar relación a leads
ALTER TABLE leads ADD COLUMN IF NOT EXISTS template_id UUID REFERENCES templates(id);
ALTER TABLE leads ADD COLUMN IF NOT EXISTS source_type VARCHAR(50) DEFAULT 'landing_page';

-- Crear índices para optimizar consultas
CREATE INDEX IF NOT EXISTS idx_templates_campaign_id ON templates(campaign_id);
CREATE INDEX IF NOT EXISTS idx_templates_landing_id ON templates(landing_id);
CREATE INDEX IF NOT EXISTS idx_template_variables_asset_id ON template_variables(asset_id);
CREATE INDEX IF NOT EXISTS idx_leads_template_id ON leads(template_id);
CREATE INDEX IF NOT EXISTS idx_leads_source_type ON leads(source_type);

-- Comentarios
COMMENT ON COLUMN templates.campaign_id IS 'ID de la campaña asociada a la plantilla (opcional)';
COMMENT ON COLUMN templates.landing_id IS 'ID de la landing page generada desde la plantilla (opcional)';
COMMENT ON COLUMN template_variables.asset_id IS 'ID del asset asociado a la variable (para variables de tipo imagen)';
COMMENT ON COLUMN leads.template_id IS 'ID de la plantilla desde la cual se capturó el lead (opcional)';
COMMENT ON COLUMN leads.source_type IS 'Tipo de fuente del lead: landing_page o template';

