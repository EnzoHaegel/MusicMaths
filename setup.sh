#!/usr/bin/env bash
# =============================================================================
# MusicMaths - Setup & Launch Script
# =============================================================================
# This script creates a Python virtual environment, installs dependencies,
# and launches the MusicMaths application.
#
# Usage:
#   ./setup.sh          # Setup + launch
#   ./setup.sh --setup  # Setup only (no launch)
#   ./setup.sh --run    # Launch only (skip setup)
# =============================================================================

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_DIR="$SCRIPT_DIR/venv"
REQUIREMENTS="$SCRIPT_DIR/requirements.txt"
APP="$SCRIPT_DIR/app.py"

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

print_header() {
    echo ""
    echo -e "${BLUE}=============================================${NC}"
    echo -e "${BLUE}     MusicMaths - Setup & Launcher${NC}"
    echo -e "${BLUE}=============================================${NC}"
    echo ""
}

print_step() {
    echo -e "${GREEN}[>]${NC} $1"
}

print_warn() {
    echo -e "${YELLOW}[!]${NC} $1"
}

print_error() {
    echo -e "${RED}[X]${NC} $1"
}

print_success() {
    echo -e "${GREEN}[OK]${NC} $1"
}

# Find Python 3
find_python() {
    if command -v python3 &>/dev/null; then
        PYTHON="python3"
        elif command -v python &>/dev/null; then
        # Check it's Python 3
        PY_VERSION=$(python --version 2>&1 | grep -oP '\d+' | head -1)
        if [ "$PY_VERSION" = "3" ]; then
            PYTHON="python"
        else
            print_error "Python 3 is required but only Python $PY_VERSION was found."
            exit 1
        fi
    else
        print_error "Python 3 not found. Please install Python 3.8+ first."
        exit 1
    fi
    
    PY_FULL_VERSION=$($PYTHON --version 2>&1)
    print_step "Found: $PY_FULL_VERSION"
}

# Setup virtual environment
setup_venv() {
    if [ -d "$VENV_DIR" ]; then
        print_step "Virtual environment already exists at $VENV_DIR"
    else
        print_step "Creating virtual environment..."
        $PYTHON -m venv "$VENV_DIR"
        print_success "Virtual environment created."
    fi
    
    # Activate venv
    if [ -f "$VENV_DIR/Scripts/activate" ]; then
        # Windows (Git Bash / MSYS)
        source "$VENV_DIR/Scripts/activate"
        elif [ -f "$VENV_DIR/bin/activate" ]; then
        # Linux / macOS
        source "$VENV_DIR/bin/activate"
    else
        print_error "Cannot find venv activation script."
        exit 1
    fi
    
    print_success "Virtual environment activated."
}

# Install dependencies
install_deps() {
    print_step "Upgrading pip..."
    pip install --upgrade pip --quiet
    
    print_step "Installing dependencies from requirements.txt..."
    pip install -r "$REQUIREMENTS"
    
    print_success "All dependencies installed."
}

# Launch the app
launch_app() {
    echo ""
    echo -e "${BLUE}=============================================${NC}"
    echo -e "${GREEN}     Launching MusicMaths...${NC}"
    echo -e "${BLUE}=============================================${NC}"
    echo ""
    python "$APP"
}

# Main
print_header
find_python

case "${1:-}" in
    --setup)
        setup_venv
        install_deps
        print_success "Setup complete. Run './setup.sh --run' to launch."
    ;;
    --run)
        setup_venv
        launch_app
    ;;
    *)
        setup_venv
        install_deps
        launch_app
    ;;
esac
