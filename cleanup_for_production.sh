#!/bin/bash

# Arcane System - Production/Migration Cleanup Script
# This script removes sensitive data and build artifacts before moving to a new system.

# Set colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}==================================================${NC}"
echo -e "${BLUE}       ARCANE SYSTEM CLEANUP & MIGRATION          ${NC}"
echo -e "${BLUE}==================================================${NC}"

# Ask for confirmation
echo -e "${YELLOW}WARNING: This will permanently delete sensitive data and local configurations.${NC}"
read -p "Are you sure you want to proceed? (y/N) " confirm
if [[ $confirm != [yY] && $confirm != [yY][eE][sS] ]]; then
    echo -e "${RED}Cleanup aborted.${NC}"
    exit 1
fi

# 1. Sensitive Files
echo -e "\n${YELLOW}Step 1: Removing sensitive configuration and data...${NC}"

# Handle root .env
if [ -f ".env" ]; then
    rm .env
    echo -e "${GREEN}[✔] Root .env removed${NC}"
fi

# Handle backend .env
if [ -f "backend/.env" ]; then
    rm backend/.env
    echo -e "${GREEN}[✔] Backend .env removed${NC}"
fi

if [ -f "backend/arcane.db" ]; then
    rm backend/arcane.db
    echo -e "${GREEN}[✔] backend/arcane.db removed (User data wiped)${NC}"
else
    echo -e "${BLUE}[-] arcane.db not found, skipping${NC}"
fi

# 2. Historical Logs & Runs
echo -e "\n${YELLOW}Step 2: Cleaning up execution logs and workflow runs...${NC}"
if [ -d "backend/runs" ]; then
    rm -rf backend/runs/*
    echo -e "${GREEN}[✔] backend/runs/ cleared${NC}"
else
    echo -e "${BLUE}[-] backend/runs/ directory not found, skipping${NC}"
fi

# 3. Large Artifacts & Models
echo -e "\n${YELLOW}Step 3: Removing bulky artifacts and downloaded models...${NC}"
if [ -d ".model" ]; then
    rm -rf .model/
    echo -e "${GREEN}[✔] .model/ directory removed${NC}"
fi

if [ -d "node_modules" ]; then
    echo -e "${BLUE}[...] Removing node_modules (this may take a moment)${NC}"
    rm -rf node_modules/
    echo -e "${GREEN}[✔] node_modules removed${NC}"
fi

# 4. Python Cache
echo -e "\n${YELLOW}Step 4: Cleaning Python cache files...${NC}"
find . -type d -name "__pycache__" -exec rm -rf {} +
echo -e "${GREEN}[✔] All __pycache__ directories removed${NC}"

echo -e "\n${BLUE}==================================================${NC}"
echo -e "${GREEN}             CLEANUP COMPLETE                     ${NC}"
echo -e "${BLUE}==================================================${NC}"
echo -e "You can now safely package and move the repository."
echo -e "On the new system, remember to:"
echo -e " 1. Recreate the .env file"
echo -e " 2. Run 'npm install' in the root"
echo -e " 3. Run the backend to initialize a new 'arcane.db'"
