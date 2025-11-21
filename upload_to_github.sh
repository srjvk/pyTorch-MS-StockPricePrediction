#!/bin/bash
# Script to upload stock-price-predictor to GitHub

echo "=========================================="
echo "Upload Stock Price Predictor to GitHub"
echo "=========================================="
echo ""

# Check if remote already exists
if git remote | grep -q origin; then
    echo "Remote 'origin' already exists:"
    git remote -v
    echo ""
    read -p "Do you want to update it? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        git remote remove origin
    else
        echo "Keeping existing remote."
        exit 0
    fi
fi

# Get GitHub username
read -p "Enter your GitHub username: " GITHUB_USERNAME

if [ -z "$GITHUB_USERNAME" ]; then
    echo "Error: GitHub username is required"
    exit 1
fi

# Get repository name
read -p "Enter repository name (default: stock-price-predictor): " REPO_NAME
REPO_NAME=${REPO_NAME:-stock-price-predictor}

echo ""
echo "Repository will be: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
echo ""
read -p "Create this repository on GitHub first, then press Enter to continue..."
echo ""

# Add remote
echo "Adding remote origin..."
git remote add origin "https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

# Ensure we're on main branch
git branch -M main

# Push to GitHub
echo "Pushing to GitHub..."
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "✓ Successfully uploaded to GitHub!"
    echo "=========================================="
    echo "View your repository at:"
    echo "https://github.com/$GITHUB_USERNAME/$REPO_NAME"
else
    echo ""
    echo "=========================================="
    echo "✗ Push failed. Common issues:"
    echo "=========================================="
    echo "1. Repository doesn't exist on GitHub - create it first at https://github.com/new"
    echo "2. Authentication required - you may need to use a personal access token"
    echo "3. Check your GitHub credentials"
fi

