BEGIN;

CREATE TABLE categories (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name varchar(100) NOT NULL CHECK (length(trim(name)) >= 2),
    description varchar(500),
    created_at timestamptz NOT NULL DEFAULT now()
);
CREATE UNIQUE INDEX category_name_unique ON categories (lower(trim(name)));

CREATE TABLE products (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    name varchar(150) NOT NULL CHECK (length(trim(name)) >= 2),
    description varchar(1000),
    price numeric(12,2) NOT NULL CHECK (price > 0),
    stock_quantity integer NOT NULL CHECK (stock_quantity >= 0),
    category_id integer NOT NULL REFERENCES categories(id) ON DELETE RESTRICT,
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE customers (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    full_name varchar(150) NOT NULL CHECK (length(trim(full_name)) >= 2),
    email varchar(254) NOT NULL UNIQUE CHECK (email = lower(email)),
    contact_number varchar(16) NOT NULL,
    delivery_address varchar(500) NOT NULL CHECK (trim(delivery_address) <> ''),
    created_at timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE orders (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    customer_id integer NOT NULL REFERENCES customers(id) ON DELETE RESTRICT,
    order_date timestamptz NOT NULL DEFAULT now(),
    total_amount numeric(26,2) NOT NULL CHECK (total_amount > 0),
    status varchar(12) NOT NULL DEFAULT 'Pending'
        CHECK (status IN ('Pending','Confirmed','Processing','Shipped','Delivered','Cancelled'))
);

CREATE TABLE order_items (
    id integer GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    order_id integer NOT NULL REFERENCES orders(id),
    product_id integer NOT NULL REFERENCES products(id),
    quantity integer NOT NULL CHECK (quantity > 0),
    unit_price numeric(12,2) NOT NULL CHECK (unit_price > 0),
    subtotal numeric(24,2) GENERATED ALWAYS AS (quantity * unit_price) STORED,
    UNIQUE (order_id, product_id)
);

CREATE INDEX products_category ON products(category_id);
CREATE INDEX customer_orders ON orders(customer_id);
CREATE INDEX item_product ON order_items(product_id);
COMMIT;
