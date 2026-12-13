-- Apply once to an existing MySQL database before deploying scrypt password hashes.
-- This migration only widens password columns; it does not delete or rewrite rows.
ALTER TABLE admin_tbl MODIFY COLUMN password VARCHAR(255) NOT NULL;
ALTER TABLE customer_tbl MODIFY COLUMN password VARCHAR(255) NOT NULL;
