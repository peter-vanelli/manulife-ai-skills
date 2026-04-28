#!/bin/bash

# Secure Credential Setup Script
# This script helps you set up secure local storage for API keys

echo "🔐 Secure API Key Setup for Jira and GitHub"
echo "=========================================="

# Check if running on macOS
if [[ "$OSTYPE" != "darwin"* ]]; then
    echo "❌ This script is designed for macOS. Please adapt for your OS."
    exit 1
fi

echo ""
echo "📝 This script will:"
echo "   1. Store your API keys securely in macOS Keychain"
echo "   2. Add environment variable exports to your shell profile"
echo "   3. Configure Git credential helper"
echo ""

read -p "Continue? (y/n): " -n 1 -r
echo ""
if [[ ! $REPLY =~ ^[Yy]$ ]]; then
    echo "Setup cancelled."
    exit 1
fi

# Get shell profile file
if [ -n "$ZSH_VERSION" ]; then
    SHELL_PROFILE="$HOME/.zshrc"
elif [ -n "$BASH_VERSION" ]; then
    SHELL_PROFILE="$HOME/.bashrc"
else
    echo "⚠️  Unknown shell. Please manually add exports to your shell profile."
    SHELL_PROFILE="$HOME/.profile"
fi

echo ""
echo "🔑 Setting up Jira API Key..."
echo "Please enter your Jira API token (input will be hidden):"
read -s jira_token
security add-generic-password -a "jira-api" -s "jira-api-key" -w "$jira_token" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ Jira API key stored in Keychain"
else
    echo "⚠️  Jira API key updated in Keychain (key already existed)"
fi

echo ""
echo "🔑 Setting up GitHub API Key..."
echo "Please enter your GitHub token (input will be hidden):"
read -s github_token
security add-generic-password -a "github-api" -s "github-api-key" -w "$github_token" 2>/dev/null
if [ $? -eq 0 ]; then
    echo "✅ GitHub API key stored in Keychain"
else
    echo "⚠️  GitHub API key updated in Keychain (key already existed)"
fi

echo ""
echo "📄 Adding environment variable exports to $SHELL_PROFILE..."

# Check if exports already exist
if ! grep -q "JIRA_API_TOKEN.*security find-generic-password" "$SHELL_PROFILE" 2>/dev/null; then
    echo "" >> "$SHELL_PROFILE"
    echo "# API Keys from macOS Keychain (added by setup_secure_credentials.sh)" >> "$SHELL_PROFILE"
    echo "export JIRA_API_TOKEN=\$(security find-generic-password -a \"jira-api\" -s \"jira-api-key\" -w 2>/dev/null)" >> "$SHELL_PROFILE"
    echo "export GITHUB_TOKEN=\$(security find-generic-password -a \"github-api\" -s \"github-api-key\" -w 2>/dev/null)" >> "$SHELL_PROFILE"
    echo "✅ Environment exports added to $SHELL_PROFILE"
else
    echo "ℹ️  Environment exports already exist in $SHELL_PROFILE"
fi

echo ""
echo "🔧 Setting up Git credential helper..."
git config --global credential.helper osxkeychain
echo "✅ Git credential helper configured"

echo ""
echo "🎉 Setup Complete!"
echo ""
echo "📋 What was configured:"
echo "   • API keys stored securely in macOS Keychain"
echo "   • Environment variables will auto-load from Keychain"
echo "   • Git will use Keychain for GitHub authentication"
echo ""
echo "🔄 To apply changes immediately:"
echo "   source $SHELL_PROFILE"
echo ""
echo "🔍 To verify setup:"
echo "   echo \$JIRA_API_TOKEN"
echo "   echo \$GITHUB_TOKEN"
echo ""
echo "🗑️  To remove stored keys later:"
echo "   security delete-generic-password -a \"jira-api\" -s \"jira-api-key\""
echo "   security delete-generic-password -a \"github-api\" -s \"github-api-key\""

# Offer to reload shell profile
echo ""
read -p "Reload shell profile now? (y/n): " -n 1 -r
echo ""
if [[ $REPLY =~ ^[Yy]$ ]]; then
    source "$SHELL_PROFILE"
    echo "✅ Shell profile reloaded"
    
    # Test the setup
    if [ -n "$JIRA_API_TOKEN" ] && [ -n "$GITHUB_TOKEN" ]; then
        echo "🎯 Success! API keys are now available as environment variables"
    else
        echo "⚠️  Please restart your terminal or run: source $SHELL_PROFILE"
    fi
fi