@echo off
title PV-VisionAI Interactive Inspection Dashboard
cd /d "%~dp0"
echo ======================================================================
echo   PV-VISIONAI: AUTONOMOUS PHOTOVOLTAIC DEFECT INSPECTION SYSTEM
echo   Final Year Project - Complete Extension of IEEE Access (Feb 2025)
echo ======================================================================
echo.
echo Launching Interactive Streamlit Dashboard...
python -m streamlit run app.py --server.port 8501 --server.headless false
pause
