#!/bin/bash
echo "═══════════════════════════════════════════════════════════"
echo "🤖 JARVIS - Complete AI Assistant Setup"
echo "═══════════════════════════════════════════════════════════"
echo ""

if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 not found"
    exit 1
fi

echo "✅ Python found"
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
    echo "✅ Packages installed"
else
    echo "❌ Installation failed"
    exit 1
fi

echo ""
echo "📁 Creating structure..."
mkdir -p core web agents skills data logs config models
echo "✅ Directories created"

echo ""
echo "⚙️  Configuration..."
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
echo "🚀 Start JARVIS:"
echo "   python jarvis.py          # Web interface"
echo "   python jarvis.py cli      # CLI mode"
echo "   python jarvis.py --upgrade # Upgrade skills"
echo ""
echo "🌐 Open: http://localhost:5000"
echo ""
echo "⚙️  Edit .env to add your API keys"
echo ""
