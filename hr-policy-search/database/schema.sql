DROP TABLE IF EXISTS policies;

CREATE TABLE policies (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    category VARCHAR(100) NOT NULL,
    effective_date DATE
);