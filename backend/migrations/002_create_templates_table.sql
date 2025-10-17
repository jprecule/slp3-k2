-- Migración: Crear tabla templates
-- Fecha: 2024-01-XX
-- Descripción: Crear tabla para almacenar plantillas HTML5 reutilizables

-- Crear enums para tipos y estados de plantillas
CREATE TYPE template_type AS ENUM ('landing_page', 'lead_capture', 'email');
CREATE TYPE template_status AS ENUM ('draft', 'published', 'archived');

-- Crear tabla templates
CREATE TABLE templates (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    company_id UUID NOT NULL REFERENCES companies(id) ON DELETE CASCADE,
    name VARCHAR(255) NOT NULL,
    description TEXT,
    template_type template_type NOT NULL DEFAULT 'landing_page',
    html_content TEXT NOT NULL,
    css_content TEXT,
    js_content TEXT,
    variables JSONB,
    preview_image VARCHAR(500),
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    status template_status NOT NULL DEFAULT 'draft',
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Crear índices para mejorar performance
CREATE INDEX idx_templates_company_id ON templates(company_id);
CREATE INDEX idx_templates_type ON templates(template_type);
CREATE INDEX idx_templates_status ON templates(status);
CREATE INDEX idx_templates_is_active ON templates(is_active);
CREATE INDEX idx_templates_company_active ON templates(company_id, is_active);
CREATE INDEX idx_templates_created_at ON templates(created_at);

-- Crear trigger para actualizar updated_at automáticamente
CREATE OR REPLACE FUNCTION update_templates_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_templates_updated_at
    BEFORE UPDATE ON templates
    FOR EACH ROW
    EXECUTE FUNCTION update_templates_updated_at();

-- Comentarios en la tabla y columnas
COMMENT ON TABLE templates IS 'Plantillas HTML5 reutilizables para landing pages';
COMMENT ON COLUMN templates.id IS 'Identificador único de la plantilla';
COMMENT ON COLUMN templates.company_id IS 'ID de la empresa propietaria';
COMMENT ON COLUMN templates.name IS 'Nombre de la plantilla';
COMMENT ON COLUMN templates.description IS 'Descripción de la plantilla';
COMMENT ON COLUMN templates.template_type IS 'Tipo de plantilla: landing_page, lead_capture, email';
COMMENT ON COLUMN templates.html_content IS 'Contenido HTML de la plantilla';
COMMENT ON COLUMN templates.css_content IS 'Contenido CSS personalizado';
COMMENT ON COLUMN templates.js_content IS 'Contenido JavaScript opcional';
COMMENT ON COLUMN templates.variables IS 'Variables personalizables en formato JSON';
COMMENT ON COLUMN templates.preview_image IS 'Ruta a imagen de preview';
COMMENT ON COLUMN templates.is_active IS 'Indica si la plantilla está activa';
COMMENT ON COLUMN templates.status IS 'Estado de la plantilla: draft, published, archived';
COMMENT ON COLUMN templates.created_at IS 'Fecha de creación';
COMMENT ON COLUMN templates.updated_at IS 'Fecha de última actualización';
