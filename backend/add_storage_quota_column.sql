-- Migration: Add storage_quota column to companies table
-- Date: 2025-10-16
-- Description: Add configurable storage quota per company

-- Add storage_quota column to companies table
ALTER TABLE companies 
ADD COLUMN storage_quota INTEGER NOT NULL DEFAULT 2147483648;

-- Add comment to the column
COMMENT ON COLUMN companies.storage_quota IS 'Cuota de almacenamiento en bytes (2GB por defecto)';

-- Update existing companies with default quota if needed
UPDATE companies 
SET storage_quota = 2147483648 
WHERE storage_quota IS NULL;
