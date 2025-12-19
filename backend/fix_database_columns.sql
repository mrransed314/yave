-- Script para agregar columnas faltantes en la base de datos

-- Agregar columnas a audit_logs si no existen
DO $$ 
BEGIN
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns 
                   WHERE table_name = 'audit_logs' AND column_name = 'cambios_anteriores') THEN
        ALTER TABLE audit_logs ADD COLUMN cambios_anteriores JSON;
    END IF;
    
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns 
                   WHERE table_name = 'audit_logs' AND column_name = 'cambios_nuevos') THEN
        ALTER TABLE audit_logs ADD COLUMN cambios_nuevos JSON;
    END IF;
END $$;

-- Agregar columna a notifications si no existe
DO $$ 
BEGIN
    IF NOT EXISTS (SELECT 1 FROM information_schema.columns 
                   WHERE table_name = 'notifications' AND column_name = 'url_accion') THEN
        ALTER TABLE notifications ADD COLUMN url_accion VARCHAR;
    END IF;
END $$;

