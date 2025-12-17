#!/bin/bash
# Script de instalación para CPU Scheduler

echo "=============================================="
echo "  CPU Scheduler - Instalación"
echo "=============================================="
echo ""

# Verificar Python
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 no está instalado"
    echo "Por favor instala Python 3.8 o superior"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2 | cut -d'.' -f1-2)
echo "✓ Python encontrado: Python $PYTHON_VERSION"

# Verificar pip
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 no está instalado"
    exit 1
fi

echo "✓ pip3 encontrado"

# Crear entorno virtual (opcional pero recomendado)
read -p "¿Deseas crear un entorno virtual? (s/n): " crear_venv

if [ "$crear_venv" = "s" ] || [ "$crear_venv" = "S" ]; then
    echo ""
    echo "Creando entorno virtual..."
    python3 -m venv venv
    
    if [ $? -eq 0 ]; then
        echo "✓ Entorno virtual creado"
        echo ""
        echo "Para activarlo:"
        echo "  Linux/Mac: source venv/bin/activate"
        echo "  Windows:   venv\\Scripts\\activate"
        echo ""
        read -p "¿Activar ahora? (s/n): " activar
        
        if [ "$activar" = "s" ] || [ "$activar" = "S" ]; then
            source venv/bin/activate
            echo "✓ Entorno virtual activado"
        fi
    else
        echo "❌ Error al crear entorno virtual"
        exit 1
    fi
fi

# Instalar dependencias
echo ""
echo "Instalando dependencias..."
pip3 install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✓ Dependencias instaladas correctamente"
else
    echo "❌ Error al instalar dependencias"
    exit 1
fi

# Crear directorios necesarios
echo ""
echo "Creando estructura de directorios..."
mkdir -p resultados
echo "✓ Directorio 'resultados' creado"

# Verificar permisos (Linux/Mac)
if [ "$(uname)" != "Windows_NT" ]; then
    chmod +x main.py 2>/dev/null
fi

echo ""
echo "=============================================="
echo "  ✓ Instalación completada exitosamente"
echo "=============================================="
echo ""
echo "Para ejecutar el programa:"
echo "  python3 main.py"
echo ""
echo "Para más información, consulta README.md"
echo ""
