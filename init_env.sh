#!/bin/bash

# Copy example environment file if .env doesn't exist
if [ ! -f .env ]; then
    echo "Creating .env file from .env.example"
    cp .env.example .env
else
    echo ".env file already exists"
fi
