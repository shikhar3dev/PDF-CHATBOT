@echo off
REM PDF Chatbot - GitHub Setup Script
REM Run this script after creating the repository at https://github.com/new

echo.
echo ========================================
echo PDF Chatbot - GitHub Setup
echo ========================================
echo.
echo This script will push your code to GitHub.
echo Make sure you've created the repository at:
echo https://github.com/new (name: pdf-chatbot)
echo.
pause

cd /d "c:\PDF Chatbot"

echo.
echo Setting up Git remote...
git remote add origin https://github.com/shikhar3dev/pdf-chatbot.git

echo Renaming branch to main...
git branch -M main

echo.
echo Pushing code to GitHub (this may take a minute)...
git push -u origin main

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo SUCCESS! 
    echo ========================================
    echo Your code is now on GitHub!
    echo Repository: https://github.com/shikhar3dev/pdf-chatbot
    echo.
    echo Next step: Deploy to Streamlit Cloud
    echo 1. Go to https://streamlit.io/cloud
    echo 2. Click "New app"
    echo 3. Select your repository
    echo 4. Click "Deploy"
    echo.
    pause
) else (
    echo.
    echo ERROR: Failed to push to GitHub
    echo Make sure:
    echo 1. You created the repo at: https://github.com/new
    echo 2. Repository name is: pdf-chatbot
    echo 3. Your GitHub auth is set up
    echo.
    pause
    exit /b 1
)
