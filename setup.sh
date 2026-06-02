#!/bin/bash
echo "═══════════════════════════════════════════════════════════"
echo "🤖 HUGO - Multi-AI Agent System Setup"
echo "═══════════════════════════════════════════════════════════"
echo ""

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found"
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
echo "✅ Python $PYTHON_VERSION found"
echo ""
echo "🔧 Creating virtual environment..."
if [ -d "venv" ]; then
    echo "✅ Virtual environment exists"
else
    python3 -m venv venv
    echo "✅ Created"
fi

echo ""
echo "🚀 Activating..."
source venv/bin/activate 2>/dev/null || . venv/Scripts/activate 2>/dev/null

echo ""
echo "📦 Installing packages..."
pip install --upgrade pip > /dev/null 2>&1
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Packages installed successfully"
else
    echo "❌ Installation failed"
    exit 1
fi

echo ""
echo "📁 Creating project structure..."
mkdir -p agents utils docs examples data logs config models
echo "✅ Directories created"

echo ""
echo "⚙️  Setting up configuration..."
if [ -f ".env" ]; then
    echo "✅ .env exists"
else
    if [ -f ".env.example" ]; then
        cp .env.example .env
        echo "✅ .env created"
    fi
fi

echo ""
echo "═══════════════════════════════════════════════════════════"
echo "✨ Setup Complete!"
echo "═══════════════════════════════════════════════════════════"
echo ""
echo "🚀 Start HUGO:"
echo "   python main.py          # Web interface"
echo "   python main.py cli      # CLI mode"
echo "   python main.py voice    # Voice mode"
echo ""
echo "🌐 Open: http://localhost:5000"
echo ""