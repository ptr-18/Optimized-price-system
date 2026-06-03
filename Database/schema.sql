create database price_optimization;
use price_optimization;

CREATE TABLE Products (
    product_id INT AUTO_INCREMENT PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category VARCHAR(50),
    cost_price DECIMAL(10,2) NOT NULL,
    current_price DECIMAL(10,2) NOT NULL,
    stock_quantity INT NOT NULL,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE Competitors (
    competitor_id INT AUTO_INCREMENT PRIMARY KEY,
    competitor_name VARCHAR(100) NOT NULL,
    website_url VARCHAR(255),
    contact_email VARCHAR(100)
);

 
CREATE TABLE Competitor_Prices (
    price_record_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    competitor_id INT NOT NULL,
    competitor_price DECIMAL(10,2) NOT NULL,
    recorded_date DATE NOT NULL,
    FOREIGN KEY (product_id) REFERENCES Products(product_id),
    FOREIGN KEY (competitor_id) REFERENCES Competitors(competitor_id)
);

CREATE TABLE Sales (
    sale_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    quantity_sold INT NOT NULL,
    selling_price DECIMAL(10,2) NOT NULL,
    sale_date DATE NOT NULL,
    FOREIGN KEY (product_id) REFERENCES Products(product_id)
);

CREATE TABLE Demand_Forecast (
    forecast_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    forecast_date DATE NOT NULL,
    predicted_demand INT NOT NULL,
    model_version VARCHAR(50),
    FOREIGN KEY (product_id) REFERENCES Products(product_id)
);

CREATE TABLE Price_Recommendations (
    recommendation_id INT AUTO_INCREMENT PRIMARY KEY,
    product_id INT NOT NULL,
    current_price DECIMAL(10,2) NOT NULL,
    recommended_price DECIMAL(10,2) NOT NULL,
    expected_revenue DECIMAL(12,2),
    generated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (product_id) REFERENCES Products(product_id)
);

CREATE TABLE Users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role VARCHAR(20) DEFAULT 'user'
);

CREATE INDEX idx_sales_product
ON Sales(product_id);

CREATE INDEX idx_forecast_product
ON Demand_Forecast(product_id);

CREATE INDEX idx_recommendation_product
ON Price_Recommendations(product_id);

CREATE INDEX idx_competitor_product
ON Competitor_Prices(product_id);



