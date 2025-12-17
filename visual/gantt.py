import matplotlib.pyplot as plt


def graficar_gantt(timeline, titulo="Diagrama de Gantt", top=10, guardar=None):
    if not timeline:
        print("⚠️  No hay datos para graficar")
        return
    
    conteo = {}
    for t in timeline:
        conteo[t["pid"]] = conteo.get(t["pid"], 0) + 1

    procesos_top = sorted(conteo, key=conteo.get, reverse=True)[:top]

    colores = {}
    colores_base = plt.cm.tab20.colors
    for i, pid in enumerate(procesos_top):
        colores[pid] = colores_base[i % len(colores_base)]

    _, ax = plt.subplots(figsize=(14, 8))
    nombres_procesos = set()
    for t in timeline:
        if t["pid"] in procesos_top:
            nombre = f"{t['name']} (PID: {t['pid']})"
            nombres_procesos.add(nombre)
            ax.barh(
                nombre,
                t["end"] - t["start"],
                left=t["start"],
                color=colores[t["pid"]],
                edgecolor="black",
                linewidth=0.5,
                alpha=0.8
            )

    ax.set_xlabel("Tiempo (unidades)", fontsize=12, fontweight='bold')
    ax.set_ylabel("Proceso", fontsize=12, fontweight='bold')
    ax.set_title(titulo, fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3, linestyle='--')
    
    plt.tight_layout()
    
    if guardar:
        plt.savefig(guardar, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico guardado en: {guardar}")
    
    plt.show()


def graficar_metricas_comparacion(metricas_rr, metricas_srtf, guardar=None):
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Comparación de Algoritmos de Planificación', fontsize=16, fontweight='bold')
    
    algoritmos = ['Round Robin', 'SRTF']
    colores = ['#3498db', '#e74c3c']
    
    ax1 = axes[0, 0]
    valores_espera = [metricas_rr['tiempo_espera_promedio'], metricas_srtf['tiempo_espera_promedio']]
    bars1 = ax1.bar(algoritmos, valores_espera, color=colores, alpha=0.7, edgecolor='black')
    ax1.set_ylabel('Tiempo (unidades)', fontweight='bold')
    ax1.set_title('Tiempo de Espera Promedio', fontweight='bold')
    ax1.grid(axis='y', alpha=0.3)
    for bar, val in zip(bars1, valores_espera):
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{val:.2f}', ha='center', va='bottom', fontweight='bold')
    
    # Gráfico 2: Turnaround Time Promedio
    ax2 = axes[0, 1]
    valores_turnaround = [metricas_rr['turnaround_promedio'], metricas_srtf['turnaround_promedio']]
    bars2 = ax2.bar(algoritmos, valores_turnaround, color=colores, alpha=0.7, edgecolor='black')
    ax2.set_ylabel('Tiempo (unidades)', fontweight='bold')
    ax2.set_title('Turnaround Time Promedio', fontweight='bold')
    ax2.grid(axis='y', alpha=0.3)
    
    for bar, val in zip(bars2, valores_turnaround):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{val:.2f}', ha='center', va='bottom', fontweight='bold')
    
    # Gráfico 3: Tiempo de Respuesta
    ax3 = axes[1, 0]
    valores_respuesta = [metricas_rr['tiempo_respuesta_promedio'], metricas_srtf['tiempo_respuesta_promedio']]
    bars3 = ax3.bar(algoritmos, valores_respuesta, color=colores, alpha=0.7, edgecolor='black')
    ax3.set_ylabel('Tiempo (unidades)', fontweight='bold')
    ax3.set_title('Tiempo de Respuesta Promedio', fontweight='bold')
    ax3.grid(axis='y', alpha=0.3)
    
    for bar, val in zip(bars3, valores_respuesta):
        height = bar.get_height()
        ax3.text(bar.get_x() + bar.get_width()/2., height,
                f'{val:.2f}', ha='center', va='bottom', fontweight='bold')
    
    # Gráfico 4: Utilización CPU y Throughput
    ax4 = axes[1, 1]
    x = range(len(algoritmos))
    width = 0.35
    
    utilizacion = [metricas_rr['utilizacion_cpu'], metricas_srtf['utilizacion_cpu']]
    throughput = [metricas_rr['throughput'] * 100, metricas_srtf['throughput'] * 100]  # Escalar para visualizar
    
    bars4_1 = ax4.bar([i - width/2 for i in x], utilizacion, width, label='Utilización CPU (%)', 
                      color='#2ecc71', alpha=0.7, edgecolor='black')
    bars4_2 = ax4.bar([i + width/2 for i in x], throughput, width, label='Throughput (x100)', 
                      color='#f39c12', alpha=0.7, edgecolor='black')
    
    ax4.set_ylabel('Valor', fontweight='bold')
    ax4.set_title('Utilización y Throughput', fontweight='bold')
    ax4.set_xticks(x)
    ax4.set_xticklabels(algoritmos)
    ax4.legend()
    ax4.grid(axis='y', alpha=0.3)
    
    # Valores sobre barras
    for bar in bars4_1:
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f}', ha='center', va='bottom', fontsize=9)
    for bar in bars4_2:
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.2f}', ha='center', va='bottom', fontsize=9)
    
    plt.tight_layout()
    
    if guardar:
        plt.savefig(guardar, dpi=300, bbox_inches='tight')
        print(f"✓ Gráfico de comparación guardado en: {guardar}")
    
    plt.show()


def graficar_distribucion_tiempos(tareas_rr, tareas_srtf, guardar=None):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    fig.suptitle('Distribución de Tiempos de Espera', fontsize=14, fontweight='bold')
    
    tiempos_rr = [t['waiting'] for t in tareas_rr]
    ax1.hist(tiempos_rr, bins=20, color='#3498db', alpha=0.7, edgecolor='black')
    ax1.set_xlabel('Tiempo de Espera', fontweight='bold')
    ax1.set_ylabel('Frecuencia', fontweight='bold')
    ax1.set_title('Round Robin', fontweight='bold')
    ax1.axvline(sum(tiempos_rr)/len(tiempos_rr), color='red', linestyle='--', 
                linewidth=2, label=f'Promedio: {sum(tiempos_rr)/len(tiempos_rr):.2f}')
    ax1.legend()
    ax1.grid(alpha=0.3)
    tiempos_srtf = [t['waiting'] for t in tareas_srtf]
    ax2.hist(tiempos_srtf, bins=20, color='#e74c3c', alpha=0.7, edgecolor='black')
    ax2.set_xlabel('Tiempo de Espera', fontweight='bold')
    ax2.set_ylabel('Frecuencia', fontweight='bold')
    ax2.set_title('SRTF', fontweight='bold')
    ax2.axvline(sum(tiempos_srtf)/len(tiempos_srtf), color='red', linestyle='--', 
                linewidth=2, label=f'Promedio: {sum(tiempos_srtf)/len(tiempos_srtf):.2f}')
    ax2.legend()
    ax2.grid(alpha=0.3)
    
    plt.tight_layout()
    
    if guardar:
        plt.savefig(guardar, dpi=300, bbox_inches='tight')
        print(f"✓ Histograma guardado en: {guardar}")
    
    plt.show()
