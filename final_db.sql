USE store_db;

ALTER TABLE products
  ADD COLUMN average_rating FLOAT DEFAULT 0.0,
  ADD COLUMN total_reviews INT DEFAULT 0; 