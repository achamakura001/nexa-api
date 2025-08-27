#!/bin/bash
# filepath: /Users/pranavikasanvi/code/nexa-api/test_db_connection.sh

echo "Testing MySQL connection..."
mysql -u qauser -pqauser2025 -e "SELECT 'Connection successful!'"

if [ $? -eq 0 ]; then
    echo "MySQL connection successful!"
else
    echo "MySQL connection failed! Make sure MySQL is running and the user/password are correct."
    exit 1
fi

echo "Checking if database exists..."
mysql -u qauser -pqauser2025 -e "SHOW DATABASES LIKE 'nexa_api'"

echo "Testing database initialization script..."
cd "$(dirname "$0")"
python3 init_db.py
