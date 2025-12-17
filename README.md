# CPU Scheduler - Round Robin & SRTF

## 📖 Descripción
Implementación de dos algoritmos de planificación de procesos que extraen y utilizan las ráfagas del CPU generadas por el sistema operativo en tiempo real:
- **Round Robin (RR)** - Algoritmo con quantum configurable
- **Shortest Remaining Time First (SRTF)** - Algoritmo de apropiación basado en tiempo restante

Este proyecto forma parte del trabajo final del curso de Sistemas Operativos.

## 🎯 Características

### Funcionalidades Implementadas
✅ Extracción de procesos reales del sistema operativo  
✅ Cálculo de ráfagas de CPU basadas en uso real de procesos  
✅ Implementación de Round Robin con quantum configurable  
✅ Implementación de SRTF (Shortest Remaining Time First)  
✅ Visualización mediante diagramas de Gantt  
✅ Cálculo de métricas de rendimiento (tiempo de espera, turnaround)  
✅ Guardado de resultados en formato TSV  
✅ Filtrado de procesos del kernel  
✅ Comparación entre algoritmos  

### Métricas Calculadas
- **Waiting Time (Tiempo de Espera)**: Tiempo que un proceso espera en la cola
- **Turnaround Time**: Tiempo total desde llegada hasta finalización
- **Response Time**: Tiempo desde llegada hasta primera ejecución
- **Average Waiting Time**: Promedio de tiempos de espera
- **CPU Utilization**: Porcentaje de utilización del CPU

## 🛠️ Requisitos del Sistema

### Software Necesario
- Python 3.8 o superior
- Sistema Operativo: Linux, macOS o Windows
- Permisos para leer información de procesos del sistema

### Dependencias Python
```
psutil>=5.9.0
matplotlib>=3.5.0
```

## 📦 Instalación

### Opción 1: Script Automático (Linux/macOS)
```bash
git clone https://github.com/JoseJesusH/CPU-Scheduler-Round-Robin-SRTF.git
cd CPU-Scheduler-Round-Robin-SRTF
bash setup.sh
```

### Opción 2: Manual (Todos los sistemas)
```bash
# 1. Clonar repositorio
git clone https://github.com/JoseJesusH/CPU-Scheduler-Round-Robin-SRTF.git
cd CPU-Scheduler-Round-Robin-SRTF

# 2. Crear entorno virtual (RECOMENDADO)
python3 -m venv venv

# 3. Activar entorno virtual
# Linux/macOS:
source venv/bin/activate
# Windows:
# venv\Scripts\activate

# 4. Instalar dependencias
pip install -r requirements.txt
```

### ✅ Compatibilidad
- ✅ **Linux**: Totalmente compatible
- ✅ **macOS**: Totalmente compatible
- ✅ **Windows**: Compatible (requiere setup.bat)

## 🚀 Uso

### Ejecución Básica
```bash
python main.py
```

El programa solicitará seleccionar el algoritmo:
```
Seleccione algoritmo (rr / srtf / comparar):
> rr
```

### Opciones Disponibles
- `1` o `rr` - Ejecutar solo Round Robin
- `2` o `srtf` - Ejecutar solo SRTF
- `3` o `comparar` - Ejecutar ambos y comparar resultados
- `4` o `quantum` - Analizar impacto del quantum (q=1,2,4,8)

### Configuración de Quantum (Round Robin)
El quantum por defecto es 2 unidades de tiempo. Para modificarlo, editar en [main.py](main.py):
```python
tareas, quantum = crear_tareas(procesos, quantum=3)  # Cambiar a valor deseado
```

## 📊 Resultados

### Archivos Generados
- `resultados_rr.tsv` - Resultados de Round Robin
- `resultados_srtf.tsv` - Resultados de SRTF
- `comparacion.tsv` - Comparación entre algoritmos (modo comparar)

### Formato TSV
```
algoritmo    pid    nombre    burst    waiting    start    end
Round Robin  1234   proceso1  5        3          0        8
```

### Visualización
El programa genera automáticamente:
1. **Diagrama de Gantt** - Muestra la ejecución de procesos en el tiempo
2. **Gráficos de Métricas** - Comparación de tiempos de espera y turnaround
3. **Estadísticas en Consola** - Resumen de métricas calculadas

## 🏗️ Estructura del Proyecto

```
.
├── main.py                 # Punto de entrada principal
├── monitor/
│   └── procesos.py        # Obtención de procesos del SO
├── planificadores/
│   ├── rr.py             # Algoritmo Round Robin
│   └── srtf.py           # Algoritmo SRTF
├── utils/
│   └── io_tsv.py         # Manejo de archivos TSV
├── visual/
│   └── gantt.py          # Visualización de diagramas
├── requirements.txt       # Dependencias del proyecto
└── README.md             # Este archivo
```

## 📚 Algoritmos Implementados

### Round Robin (RR)
- **Tipo**: Apropiativo (preemptive)
- **Quantum**: Configurable (default: 2)
- **Complejidad**: O(n)
- **Ventajas**: Equitativo, bueno para sistemas interactivos
- **Desventajas**: Overhead de cambio de contexto

### SRTF (Shortest Remaining Time First)
- **Tipo**: Apropiativo
- **Criterio**: Menor tiempo restante
- **Complejidad**: O(n log n)
- **Ventajas**: Minimiza tiempo de espera promedio
- **Desventajas**: Puede causar inanición de procesos largos

## 🔍 Metodología

### 1. Captura de Procesos
- Utiliza librería `psutil` para obtener procesos del sistema
- Filtra procesos del kernel y threads del sistema
- Calcula uso de CPU en tiempo real

### 2. Cálculo de Ráfagas
- Basado en el porcentaje de uso de CPU
- Fórmula: `burst = max(1, ceil(cpu_percent / 10))`
- Normalización para mantener valores manejables

### 3. Simulación
- Simula la ejecución de procesos sin afectar el sistema real
- Calcula métricas en tiempo de simulación
- Genera timeline de ejecución

### 4. Análisis
- Calcula métricas de rendimiento
- Compara algoritmos
- Genera visualizaciones

## 🧪 Ejemplos de Ejecución

### Ejemplo 1: Round Robin
```bash
$ python main.py
✓ Obteniendo procesos del sistema…
✓ Procesos encontrados: 129
Seleccione algoritmo (rr / srtf / comparar):
> rr

=== ROUND ROBIN (Quantum=2) ===
✓ Procesos ejecutados: 129
✓ Tiempo total: 183
✓ Tiempo de espera promedio: 91.5
✓ Turnaround promedio: 92.9
✓ Utilización CPU: 100.0%

✓ Resultados guardados en resultados_rr.tsv
✓ Gráfico de Gantt generado
```

### Ejemplo 2: Comparación
```bash
$ python main.py
Seleccione algoritmo (rr / srtf / comparar):
> comparar

=== COMPARACIÓN RR vs SRTF ===
                        RR      SRTF
Tiempo Espera Prom.:    91.5    45.2
Turnaround Prom.:       92.9    46.6
Procesos:               129     129
```

## 🐛 Problemas Conocidos

### Permisos en Linux
Si aparece error de permisos al leer procesos:
```bash
sudo python main.py
```

### Procesos Filtrados
El sistema filtra automáticamente:
- Threads del kernel (kworker, ksoftirqd, etc.)
- Procesos sin línea de comandos
- Procesos hijos de init/kthreadd

## 👥 Autores
- José Jesús Huertas
- [Agregar otros integrantes del equipo]

## 📄 Licencia
Este proyecto es parte de un trabajo académico para el curso de Sistemas Operativos.

## 🔗 Referencias
- [psutil Documentation](https://psutil.readthedocs.io/)
- [Operating System Concepts - Silberschatz](https://www.os-book.com/)
- [Python Matplotlib](https://matplotlib.org/)

---

**Nota**: Este proyecto fue desarrollado con fines educativos para demostrar el funcionamiento de algoritmos de planificación de CPU.
