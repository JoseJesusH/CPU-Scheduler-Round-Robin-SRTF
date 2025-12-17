def calcular_metricas(tareas_finalizadas, tiempo_total):
    if not tareas_finalizadas:
        return {
            "total_procesos": 0,
            "tiempo_total": 0,
            "tiempo_espera_promedio": 0,
            "turnaround_promedio": 0,
            "tiempo_respuesta_promedio": 0,
            "utilizacion_cpu": 0,
            "throughput": 0
        }
    
    n_procesos = len(tareas_finalizadas)
    
    tiempos_espera = [t["waiting"] for t in tareas_finalizadas]
    tiempo_espera_promedio = sum(tiempos_espera) / n_procesos
    
    turnaround_times = [t["completion"] for t in tareas_finalizadas]
    turnaround_promedio = sum(turnaround_times) / n_procesos
    
    tiempos_respuesta = [t.get("start", 0) for t in tareas_finalizadas]
    tiempo_respuesta_promedio = sum(tiempos_respuesta) / n_procesos
    
    total_burst = sum(t["burst"] for t in tareas_finalizadas)
    utilizacion_cpu = (total_burst / tiempo_total * 100) if tiempo_total > 0 else 0
    
    throughput = n_procesos / tiempo_total if tiempo_total > 0 else 0
    
    return {
        "total_procesos": n_procesos,
        "tiempo_total": tiempo_total,
        "tiempo_espera_promedio": round(tiempo_espera_promedio, 2),
        "turnaround_promedio": round(turnaround_promedio, 2),
        "tiempo_respuesta_promedio": round(tiempo_respuesta_promedio, 2),
        "utilizacion_cpu": round(utilizacion_cpu, 2),
        "throughput": round(throughput, 4),
        "tiempo_espera_min": min(tiempos_espera),
        "tiempo_espera_max": max(tiempos_espera),
        "turnaround_min": min(turnaround_times),
        "turnaround_max": max(turnaround_times)
    }


def imprimir_metricas(metricas, algoritmo):
    print(f"\n{'='*50}")
    print(f"  MÉTRICAS DE RENDIMIENTO - {algoritmo.upper()}")
    print(f"{'='*50}")
    print(f"Total de procesos:          {metricas['total_procesos']}")
    print(f"Tiempo total de ejecución:  {metricas['tiempo_total']} unidades")
    print("\nTiempos de Espera:")
    print(f"  • Promedio:               {metricas['tiempo_espera_promedio']}")
    print(f"  • Mínimo:                 {metricas['tiempo_espera_min']}")
    print(f"  • Máximo:                 {metricas['tiempo_espera_max']}")
    print("\nTurnaround Time:")
    print(f"  • Promedio:               {metricas['turnaround_promedio']}")
    print(f"  • Mínimo:                 {metricas['turnaround_min']}")
    print(f"  • Máximo:                 {metricas['turnaround_max']}")
    print("\nTiempo de Respuesta:")
    print(f"  • Promedio:               {metricas['tiempo_respuesta_promedio']}")
    print("\nRendimiento del Sistema:")
    print(f"  • Utilización CPU:        {metricas['utilizacion_cpu']}%")
    print(f"  • Throughput:             {metricas['throughput']} procesos/unidad")
    print(f"{'='*50}\n")


def comparar_algoritmos(metricas_rr, metricas_srtf):
    comparacion = {
        "algoritmo_mejor_espera": "RR" if metricas_rr["tiempo_espera_promedio"] < metricas_srtf["tiempo_espera_promedio"] else "SRTF",
        "algoritmo_mejor_turnaround": "RR" if metricas_rr["turnaround_promedio"] < metricas_srtf["turnaround_promedio"] else "SRTF",
        "algoritmo_mejor_respuesta": "RR" if metricas_rr["tiempo_respuesta_promedio"] < metricas_srtf["tiempo_respuesta_promedio"] else "SRTF",
        "diferencia_espera": abs(metricas_rr["tiempo_espera_promedio"] - metricas_srtf["tiempo_espera_promedio"]),
        "diferencia_turnaround": abs(metricas_rr["turnaround_promedio"] - metricas_srtf["turnaround_promedio"]),
        "diferencia_respuesta": abs(metricas_rr["tiempo_respuesta_promedio"] - metricas_srtf["tiempo_respuesta_promedio"]),
    }
    
    return comparacion


def imprimir_comparacion(metricas_rr, metricas_srtf, comparacion):
    print(f"\n{'='*85}")
    print(f"{'COMPARACIÓN CUANTITATIVA: ROUND ROBIN vs SRTF':^85}")
    print(f"{'='*85}")
    print(f"{'Métrica':<30} {'Round Robin':>17} {'SRTF':>17} {'Mejora %':>17}")
    print(f"{'-'*85}")
    
    def calcular_mejora(rr_val, srtf_val):
        if rr_val == 0:
            return 0
        mejora = ((rr_val - srtf_val) / rr_val) * 100
        return round(mejora, 2)
    
    mejora_espera = calcular_mejora(metricas_rr["tiempo_espera_promedio"], metricas_srtf["tiempo_espera_promedio"])
    mejora_turnaround = calcular_mejora(metricas_rr["turnaround_promedio"], metricas_srtf["turnaround_promedio"])
    mejora_respuesta = calcular_mejora(metricas_rr["tiempo_respuesta_promedio"], metricas_srtf["tiempo_respuesta_promedio"])
    
    metricas_lista = [
        ("Total de procesos", "total_procesos", "", None),
        ("Tiempo total", "tiempo_total", "", None),
        ("Tiempo espera promedio", "tiempo_espera_promedio", "", mejora_espera),
        ("Turnaround promedio", "turnaround_promedio", "", mejora_turnaround),
        ("Tiempo respuesta promedio", "tiempo_respuesta_promedio", "", mejora_respuesta),
        ("Utilización CPU", "utilizacion_cpu", "%", None),
        ("Throughput", "throughput", "", None),
    ]
    
    for nombre, key, sufijo, mejora in metricas_lista:
        rr_val = metricas_rr[key]
        srtf_val = metricas_srtf[key]
        rr_str = f"{rr_val}{sufijo}"
        srtf_str = f"{srtf_val}{sufijo}"
        mejora_str = f"{mejora:+.2f}%" if mejora is not None else "-"
        print(f"{nombre:<30} {rr_str:>17} {srtf_str:>17} {mejora_str:>17}")
    
    print(f"{'-'*85}")
    print(f"\n{'ANÁLISIS DE MEJORA':^85}")
    print(f"{'-'*85}")
    if mejora_espera > 0:
        print(f"✓ SRTF reduce el tiempo de espera hasta {mejora_espera:.1f}%")
    if mejora_turnaround > 0:
        print(f"✓ SRTF reduce el turnaround time hasta {mejora_turnaround:.1f}%")
    if mejora_respuesta > 0:
        print(f"✓ SRTF reduce el tiempo de respuesta hasta {mejora_respuesta:.1f}%")
    
    if mejora_espera < 0:
        print(f"✓ Round Robin reduce el tiempo de espera hasta {abs(mejora_espera):.1f}%")
    if mejora_turnaround < 0:
        print(f"✓ Round Robin reduce el turnaround time hasta {abs(mejora_turnaround):.1f}%")
    if mejora_respuesta < 0:
        print(f"✓ Round Robin reduce el tiempo de respuesta hasta {abs(mejora_respuesta):.1f}%")
    
    print(f"\n🏆 Mejor en tiempo de espera: {comparacion['algoritmo_mejor_espera']}")
    print(f"🏆 Mejor en turnaround: {comparacion['algoritmo_mejor_turnaround']}")
    print(f"🏆 Mejor en tiempo de respuesta: {comparacion['algoritmo_mejor_respuesta']}")
    print(f"{'='*85}\n")
