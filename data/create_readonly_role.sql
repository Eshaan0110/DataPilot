CREATE ROLE datapilot_readonly
LOGIN
PASSWORD '123data';

-- Allow it to connect to our database.
GRANT CONNECT ON DATABASE datapilot
TO datapilot_readonly;

-- Allow access to the public schema.
GRANT USAGE ON SCHEMA public
TO datapilot_readonly;

-- Allow reading existing tables.
GRANT SELECT ON ALL TABLES IN SCHEMA public
TO datapilot_readonly;

-- Automatically grant read access to future tables
-- created by datapilot_user.
ALTER DEFAULT PRIVILEGES
FOR ROLE datapilot_user
IN SCHEMA public
GRANT SELECT ON TABLES TO datapilot_readonly;

-- Explicitly prevent creating objects in this schema.
REVOKE CREATE ON SCHEMA public
FROM datapilot_readonly;
