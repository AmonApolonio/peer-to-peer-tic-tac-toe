@echo off
start "Peer X" cmd /k python main.py
start "Peer O" cmd /k python main.py --connect 127.0.0.1:5000
