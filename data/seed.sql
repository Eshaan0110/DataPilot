CREATE TABLE IF NOT EXISTS customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) UNIQUE NOT NULL,
    city VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    category VARCHAR(100),
    price NUMERIC(10, 2) NOT NULL,
    stock INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS orders (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(id),
    order_date DATE DEFAULT CURRENT_DATE,
    status VARCHAR(30) DEFAULT 'pending'
);

CREATE TABLE IF NOT EXISTS order_items (
    id SERIAL PRIMARY KEY,
    order_id INTEGER REFERENCES orders(id),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER NOT NULL,
    unit_price NUMERIC(10, 2) NOT NULL
);

-- Sample customers
INSERT INTO customers (id, name, email, city) VALUES
(1, 'Aarav Sharma', 'aarav@example.com', 'Mumbai'),
(2, 'Diya Nair', 'diya@example.com', 'Bangalore'),
(3, 'Kabir Rao', 'kabir@example.com', 'Chennai'),
(4, 'Ananya Iyer', 'ananya@example.com', 'Mumbai'),
(5, 'Rohan Mehta', 'rohan@example.com', 'Delhi')
ON CONFLICT (id) DO NOTHING;

-- Sample products
INSERT INTO products (id, name, category, price, stock) VALUES
(1, 'Laptop', 'Electronics', 65000, 12),
(2, 'Headphones', 'Electronics', 2500, 40),
(3, 'Office Chair', 'Furniture', 8500, 15),
(4, 'Notebook', 'Stationery', 120, 200),
(5, 'Mechanical Keyboard', 'Electronics', 4500, 25)
ON CONFLICT (id) DO NOTHING;

-- Sample orders
INSERT INTO orders (id, customer_id, order_date, status) VALUES
(1, 1, '2026-11-01', 'delivered'),
(2, 2, '2026-11-03', 'delivered'),
(3, 1, '2026-11-10', 'shipped'),
(4, 3, '2026-11-12', 'pending'),
(5, 4, '2026-11-15', 'delivered'),
(6, 5, '2026-11-18', 'cancelled')
ON CONFLICT (id) DO NOTHING;

-- Products within each order
INSERT INTO order_items (id, order_id, product_id, quantity, unit_price) VALUES
(1, 1, 1, 1, 65000),
(2, 1, 2, 2, 2500),
(3, 2, 3, 1, 8500),
(4, 3, 5, 1, 4500),
(5, 3, 2, 1, 2500),
(6, 4, 4, 5, 120),
(7, 5, 1, 1, 65000),
(8, 5, 4, 3, 120),
(9, 6, 2, 1, 2500)
ON CONFLICT (id) DO NOTHING;
