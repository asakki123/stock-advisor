@echo off
cd /d "%~dp0"
echo ==========================================
echo Uploading Stock Advisor to GitHub...
echo ==========================================

:: Remove existing git if any (to be safe)
if exist .git rmdir /s /q .git
if exist frontend\.git rmdir /s /q frontend\.git

if exist frontend\.git rmdir /s /q frontend\.git


:: Initialize Git
git init
git branch -M main

:: Add all files
echo Adding files...
git add .

:: Commit
echo Committing...
git commit -m "Upload Stock Advisor"

:: Add Remote
git remote add origin https://github.com/asakki123/stock-advisor.git

:: Push
echo Pushing to GitHub...
echo (If a login window pops up, please sign in!)
git push -u origin main --force

echo.
echo ==========================================
if %errorlevel% neq 0 (
    echo [ERROR] Upload failed. Please check the login window.
) else (
    echo [SUCCESS] Upload complete!
)
echo ==========================================
pause
