#!/bin/bash

# Create MySQL database and tables
mysql -u"$MYSQL_USER" -p"$MYSQL_PASSWORD" -e "CREATE DATABASE IF NOT EXISTS $MYSQL_DATABASE; USE $MYSQL_DATABASE; 
-- Add your table creation SQL here, for example:
-- CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255));
"

# Activate virtual environment
source venv/bin/activate

# Run tests
pytest
