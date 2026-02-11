#!/usr/bin/env python3
"""
========================================================================
EMOTION CLASSIFIER - ONE-CLICK LAUNCHER (PYTHON)
========================================================================
Cross-platform script to start the application with one click
Works on Windows, macOS, and Linux
========================================================================
"""

import os
import sys
import subprocess
import time
import webbrowser
import platform
from pathlib import Path

# ========================================================================
# CONFIGURATION
# ========================================================================

APP_NAME = "Emotion Classifier"
BACKEND_PORT = 5000
FRONTEND_PORT = 8000
BACKEND_URL = f"http://localhost:{BACKEND_PORT}"
FRONTEND_URL = f"http://localhost:{FRONTEND_PORT}"
BACKEND_STARTUP_TIME = 6  # seconds
FRONTEND_STARTUP_TIME = 3  # seconds

# ========================================================================
# COLOR OUTPUT
# ========================================================================

class Colors:
    """ANSI color codes for terminal output"""
    RESET = '\033[0m'
    BOLD = '\033[1m'
    GREEN = '\033[92m'
    BLUE = '\033[94m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    
    @staticmethod
    def disable():
        """Disable colors for Windows cmd.exe"""
        Colors.RESET = ''
        Colors.BOLD = ''
        Colors.GREEN = ''
        Colors.BLUE = ''
        Colors.YELLOW = ''
        Colors.RED = ''


# Disable colors on Windows
if platform.system() == 'Windows':
    Colors.disable()

# ========================================================================
# HELPER FUNCTIONS
# ========================================================================

def print_header():
    """Print application header"""
    print()
    print("=" * 72)
    print(f"{Colors.BOLD}{Colors.BLUE}      {APP_NAME.upper()} - ONE-CLICK LAUNCHER{Colors.RESET}")
    print("=" * 72)
    print()


def print_success(message):
    """Print success message"""
    print(f"{Colors.GREEN}[SUCCESS]{Colors.RESET} {message}")


def print_info(message):
    """Print info message"""
    print(f"{Colors.BLUE}[INFO]{Colors.RESET} {message}")


def print_warning(message):
    """Print warning message"""
    print(f"{Colors.YELLOW}[WARNING]{Colors.RESET} {message}")


def print_error(message):
    """Print error message"""
    print(f"{Colors.RED}[ERROR]{Colors.RESET} {message}")


def check_python():
    """Check if Python is available"""
    print_info(f"Python version: {sys.version.split()[0]}")
    if sys.version_info < (3, 9):
        print_error("Python 3.9 or higher required!")
        sys.exit(1)
    print_success("Python version OK!")
    print()


def check_files():
    """Check if required files exist"""
    required_files = ['app.py', 'index.html', 'requirements.txt']
    
    for filename in required_files:
        if not Path(filename).exists():
            print_error(f"Required file not found: {filename}")
            print_info(f"Please make sure you're in the correct directory")
            sys.exit(1)
    
    print_success("All required files found!")
    print()


def install_dependencies():
    """Install Python dependencies"""
    print_info("Checking Python dependencies...")
    
    try:
        # Try pip
        result = subprocess.run(
            [sys.executable, '-m', 'pip', 'install', '-q', '-r', 'requirements.txt'],
            capture_output=True,
            timeout=120
        )
        
        if result.returncode == 0:
            print_success("Dependencies ready!")
            print()
            return True
    except Exception as e:
        print_warning(f"Failed to install dependencies: {e}")
        return False


def start_backend():
    """Start Flask backend server"""
    print_info("Starting backend server...")
    
    try:
        if platform.system() == 'Windows':
            # Windows: start in separate window
            subprocess.Popen(
                [sys.executable, 'app.py'],
                creationflags=subprocess.CREATE_NEW_CONSOLE,
                cwd=os.getcwd()
            )
        else:
            # macOS/Linux: start in background
            subprocess.Popen(
                [sys.executable, 'app.py'],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                cwd=os.getcwd()
            )
        
        print_info(f"Backend running on {BACKEND_URL}")
        print_info(f"Waiting {BACKEND_STARTUP_TIME} seconds for backend to load...")
        time.sleep(BACKEND_STARTUP_TIME)
        print_success("Backend started!")
        print()
        return True
    except Exception as e:
        print_error(f"Failed to start backend: {e}")
        return False


def start_frontend():
    """Start HTTP frontend server"""
    print_info("Starting frontend server...")
    
    try:
        if platform.system() == 'Windows':
            # Windows: start in separate window
            subprocess.Popen(
                [sys.executable, '-m', 'http.server', str(FRONTEND_PORT)],
                creationflags=subprocess.CREATE_NEW_CONSOLE,
                cwd=os.getcwd()
            )
        else:
            # macOS/Linux: start in background
            subprocess.Popen(
                [sys.executable, '-m', 'http.server', str(FRONTEND_PORT)],
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                cwd=os.getcwd()
            )
        
        print_info(f"Frontend running on {FRONTEND_URL}")
        print_info(f"Waiting {FRONTEND_STARTUP_TIME} seconds for frontend to load...")
        time.sleep(FRONTEND_STARTUP_TIME)
        print_success("Frontend started!")
        print()
        return True
    except Exception as e:
        print_error(f"Failed to start frontend: {e}")
        return False


def open_browser():
    """Open application in default browser"""
    print_info("Opening application in browser...")
    
    try:
        webbrowser.open(FRONTEND_URL, new=2)
        time.sleep(1)
        print_success("Browser opened!")
        print()
        return True
    except Exception as e:
        print_warning(f"Could not open browser: {e}")
        print_info(f"Please open {FRONTEND_URL} manually in your browser")
        print()
        return False


def print_summary():
    """Print application summary"""
    print("=" * 72)
    print(f"{Colors.BOLD}{Colors.GREEN}APPLICATION STARTED SUCCESSFULLY!{Colors.RESET}")
    print("=" * 72)
    print()
    print(f"📱 Frontend: {Colors.BOLD}{FRONTEND_URL}{Colors.RESET}")
    print(f"⚙️  Backend:  {Colors.BOLD}{BACKEND_URL}{Colors.RESET}")
    print()
    print("Ready to detect emotions!")
    print()
    print("How to use:")
    print("  1. Enter text in the 'Detect Emotion' section")
    print("  2. Click 'Analyze Emotion' button")
    print("  3. See results with emotions and confidence scores")
    print()
    print("Features:")
    print("  ✨ Home       - Overview and features")
    print("  🔍 Detect     - Analyze text for emotions")
    print("  📋 History    - View previous analyses")
    print("  ℹ️  About      - Project information")
    print()
    print("=" * 72)
    print()
    
    if platform.system() == 'Windows':
        print("On Windows, two command windows should have opened:")
        print("  • Emotion Classifier - Backend  (Flask server)")
        print("  • Emotion Classifier - Frontend (Web server)")
        print()
        print(f"{Colors.YELLOW}DO NOT CLOSE THESE WINDOWS while using the app!{Colors.RESET}")
        print()
    else:
        print("The application is running in the background.")
        print()
        print(f"{Colors.YELLOW}To stop the application:{Colors.RESET}")
        print("  • Press Ctrl+C in this terminal")
        print("  • Or close this terminal window")
        print()
    
    print("=" * 72)


# ========================================================================
# MAIN EXECUTION
# ========================================================================

def main():
    """Main launcher function"""
    try:
        print_header()
        
        # Step 1: Check Python version
        check_python()
        
        # Step 2: Check required files
        check_files()
        
        # Step 3: Install dependencies
        install_dependencies()
        
        # Step 4: Start backend
        if not start_backend():
            sys.exit(1)
        
        # Step 5: Start frontend
        if not start_frontend():
            sys.exit(1)
        
        # Step 6: Open browser
        open_browser()
        
        # Step 7: Print summary
        print_summary()
        
        # Keep the script running
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print()
            print_info("Shutting down...")
            print_info("Please close the backend and frontend windows")
            print_success("Goodbye! 👋")
            sys.exit(0)
    
    except Exception as e:
        print()
        print_error(f"Unexpected error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()