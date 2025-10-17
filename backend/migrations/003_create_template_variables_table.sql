-- Migración: Crear tabla template_variables
-- Fecha: 2024-01-XX
-- Descripción: Crear tabla para gestionar variables personalizables de plantillas

-- Crear enum para tipos de variables
CREATE TYPE variable_type AS ENUM ('text', 'image', 'color', 'url');

-- Crear tabla template_variables
CREATE TABLE template_variables (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    template_id UUID NOT NULL REFERENCES templates(id) ON DELETE CASCADE,
    variable_name VARCHAR(255) NOT NULL,
    variable_type variable_type NOT NULL DEFAULT 'text',
    default_value VARCHAR(500),
    is_required BOOLEAN NOT NULL DEFAULT FALSE,
    placeholder VARCHAR(255),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Crear índices para mejorar performance
CREATE INDEX idx_template_variables_template_id ON template_variables(template_id);
CREATE INDEX idx_template_variables_name ON template_variables(variable_name);
CREATE INDEX idx_template_variables_type ON template_variables(variable_type);
CREATE INDEX idx_template_variables_required ON template_variables(is_required);

-- Crear trigger para actualizar updated_at automáticamente
CREATE OR REPLACE FUNCTION update_template_variables_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ language 'plpgsql';

CREATE TRIGGER update_template_variables_updated_at
    BEFORE UPDATE ON template_variables
    FOR EACH ROW
    EXECUTE FUNCTION update_template_variables_updated_at();

-- Agregar constraint para evitar nombres de variables duplicados en la misma plantilla
ALTER TABLE template_variables 
ADD CONSTRAINT unique_variable_name_per_template 
UNIQUE (template_id, variable_name);

-- Comentarios en la tabla y columnas
COMMENT ON TABLE template_variables IS 'Variables personalizables de las plantillas';
COMMENT ON COLUMN template_variables.id IS 'Identificador único de la variable';
COMMENT ON COLUMN template_variables.template_id IS 'ID de la plantilla a la que pertenece';
COMMENT ON COLUMN template_variables.variable_name IS 'Nombre de la variable (ej: {{logo}}, {{nombre_empresa}})';
COMMENT ON COLUMN template_variables.variable_type IS 'Tipo de variable: text, image, color, url';
COMMENT ON COLUMN template_variables.default_value IS 'Valor por defecto de la variable';
COMMENT ON COLUMN template_variables.is_required IS 'Indica si la variable es obligatoria';
COMMENT ON COLUMN template_variables.placeholder IS 'Texto placeholder para la variable';
COMMENT ON COLUMN template_variables.created_at IS 'Fecha de creación';
COMMENT ON COLUMN template_variables.updated_at IS 'Fecha de última actualización';
