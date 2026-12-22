CREATE TABLE IF NOT EXISTS nutrition (
    food_id VARCHAR(5) PRIMARY KEY,
    food_name TEXT NOT NULL,
    calories NUMERIC(7,2) NOT NULL,
    protein NUMERIC(7,2) NOT NULL,
    fat NUMERIC(7,2) NOT NULL,
    carbs NUMERIC(7,2) NOT NULL,
    fiber NUMERIC(7,2),
    sugar NUMERIC(7,2),
    sodium NUMERIC(7,2),
    cholesterol NUMERIC(7,2)
);