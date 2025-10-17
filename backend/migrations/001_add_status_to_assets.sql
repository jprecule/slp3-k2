-- Migración: Agregar campo status a tabla assets
-- Fecha: 2024-01-XX
-- Descripción: Agregar campo status para implementar soft deletes en assets

-- Crear enum para status de assets
CREATE TYPE asset_status AS ENUM ('active', 'deleted', 'archived');

-- Agregar columna status a tabla assets
ALTER TABLE assets 
ADD COLUMN status asset_status NOT NULL DEFAULT 'active';

-- Crear índice para mejorar performance en consultas por status
CREATE INDEX idx_assets_status ON assets(status);

-- Crear índice compuesto para consultas por empresa y status
CREATE INDEX idx_assets_company_status ON assets(company_id, status);

-- Comentario en la columna
COMMENT ON COLUMN assets.status IS 'Estado del asset: active, deleted, archived';
