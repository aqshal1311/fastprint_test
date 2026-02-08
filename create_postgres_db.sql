-- Script untuk membuat database PostgreSQL
-- Jalankan dengan: psql -U postgres -f create_postgres_db.sql

-- Buat database
CREATE DATABASE fastprint_db;

-- Beri akses ke user postgres
GRANT ALL PRIVILEGES ON DATABASE fastprint_db TO postgres;
