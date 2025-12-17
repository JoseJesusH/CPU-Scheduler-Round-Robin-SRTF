#!/usr/bin/env python3
"""
CPU Scheduler - Round Robin & SRTF
Sistema de planificación de procesos con extracción de ráfagas del CPU en tiempo real.
"""

import os
import csv
from monitor.procesos import obtener_procesos, crear_tareas
from planificadores.rr import round_robin
from planificadores.srtf import srtf
from visual.gantt import graficar_gantt, graficar_metricas_comparacion, graficar_distribucion_tiempos
from utils.io_tsv import timestamp, guardar_meta_tsv
from utils.metricas import calcular_metricas, imprimir_metricas, comparar_algoritmos, imprimir_comparacion


def guardar_tsv(nombre, tareas_fin, algoritmo):
    os.makedirs('resultados', exist_ok=True)
    ruta = os.path.join('resultados', nombre)
    
    with open(ruta, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["algoritmo", "pid", "nombre", "burst", "waiting", "start", "end", "cpu_percent"])

        for t in tareas_fin:
            start_time = t.get("start", "N/A")
            end_time = t.get("completion", "N/A")
            cpu_percent = t.get("cpu_percent", "N/A")

            w.writerow([
                algoritmo,
                t["pid"],
                t["name"],
                t["burst"],
                t["waiting"], 
                start_time,
                end_time,
                cpu_percent
            ])
    
    print(f"✓ Resultados guardados en: {ruta}")


def guardar_metricas_tsv(metricas, algoritmo, archivo="resultados/metricas.tsv"):
    existe = os.path.exists(archivo)
    
    with open(archivo, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        
        if not existe:
            w.writerow([
                "timestamp", "algoritmo", "total_procesos", "tiempo_total",
                "tiempo_espera_promedio", "turnaround_promedio", "tiempo_respuesta_promedio",
                "utilizacion_cpu", "throughput"
            ])
        
        w.writerow([
            timestamp(),
            algoritmo,
            metricas["total_procesos"],
            metricas["tiempo_total"],
            metricas["tiempo_espera_promedio"],
            metricas["turnaround_promedio"],
            metricas["tiempo_respuesta_promedio"],
            metricas["utilizacion_cpu"],
            metricas["throughput"]
        ])


def ejecutar_round_robin(procesos, quantum=2, mostrar_graficos=True):
    print(f"\n{'='*60}")
    print(f"  EJECUTANDO ROUND ROBIN (Quantum={quantum})")
    print(f"{'='*60}")
    
    tareas, quantum = crear_tareas(procesos, quantum=quantum)
    print(f"✓ Tareas creadas: {len(tareas)}")
    
    timeline, tareas_fin, _ = round_robin(tareas, quantum)
    print("✓ Simulación completada")
    
    tiempo_total = max(t["completion"] for t in tareas_fin) if tareas_fin else 0
    metricas = calcular_metricas(tareas_fin, tiempo_total)
    
    guardar_tsv("resultados_rr.tsv", tareas_fin, "Round Robin")
    guardar_metricas_tsv(metricas, "Round Robin")
    imprimir_metricas(metricas, "Round Robin")
    if mostrar_graficos:
        graficar_gantt(timeline, titulo=f"Round Robin (Quantum={quantum})", 
                      guardar="resultados/gantt_rr.png")
    
    return timeline, tareas_fin, metricas


def ejecutar_srtf(procesos, mostrar_graficos=True):
    print(f"\n{'='*60}")
    print(f"  EJECUTANDO SRTF (Shortest Remaining Time First)")
    print(f"{'='*60}")
    
    tareas, _ = crear_tareas(procesos)
    print(f"✓ Tareas creadas: {len(tareas)}")
    
    timeline, tareas_fin, _ = srtf(tareas)
    print("✓ Simulación completada")
    
    tiempo_total = max(t["completion"] for t in tareas_fin) if tareas_fin else 0
    metricas = calcular_metricas(tareas_fin, tiempo_total)
    
    guardar_tsv("resultados_srtf.tsv", tareas_fin, "SRTF")
    guardar_metricas_tsv(metricas, "SRTF")
    imprimir_metricas(metricas, "SRTF")
    if mostrar_graficos:
        graficar_gantt(timeline, titulo="SRTF (Shortest Remaining Time First)", 
                      guardar="resultados/gantt_srtf.png")
    
    return timeline, tareas_fin, metricas


def analizar_impacto_quantum(procesos):
    print(f"\n{'='*60}")
    print("  ANÁLISIS DE IMPACTO DEL QUANTUM")
    print(f"{'='*60}")
    
    quantums = [1, 2, 4, 8]
    resultados = []
    
    for q in quantums:
        print(f"\n→ Ejecutando con Quantum = {q}")
        _, tareas_fin, metricas = ejecutar_round_robin(procesos, quantum=q, mostrar_graficos=False)
        resultados.append((q, metricas))
    
    print(f"\n{'='*85}")
    print(f"{'RESULTADOS DEL ANÁLISIS DE QUANTUM':^85}")
    print(f"{'='*85}")
    print(f"{'Quantum':<12} {'Espera Avg':>15} {'Turnaround Avg':>18} {'Respuesta Avg':>18} {'CPU %':>12}")
    print(f"{'-'*85}")
    
    for q, m in resultados:
        print(f"{q:<12} {m['tiempo_espera_promedio']:>15.2f} {m['turnaround_promedio']:>18.2f} "
              f"{m['tiempo_respuesta_promedio']:>18.2f} {m['utilizacion_cpu']:>12.2f}")
    
    print(f"{'='*85}")
    print(f"\n{'INTERPRETACIÓN':^85}")
    print(f"{'-'*85}")
    print("• Quantum pequeño (q=1): Más cambios de contexto, mejor tiempo de respuesta")
    print("• Quantum medio (q=2-4): Balance entre respuesta y overhead")
    print("• Quantum grande (q=8): Menos cambios de contexto, similar a FCFS")
    print(f"{'='*85}\n")
    
    with open("resultados/analisis_quantum.tsv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["quantum", "tiempo_espera", "turnaround", "tiempo_respuesta", "cpu_utilization"])
        for q, m in resultados:
            w.writerow([q, m['tiempo_espera_promedio'], m['turnaround_promedio'], 
                       m['tiempo_respuesta_promedio'], m['utilizacion_cpu']])
    
    print("✓ Análisis guardado en: resultados/analisis_quantum.tsv")


def comparar_planificadores(procesos):
    print(f"\n{'='*60}")
    print("  MODO COMPARACIÓN: RR vs SRTF")
    print(f"{'='*60}")
    
    _, tareas_rr, metricas_rr = ejecutar_round_robin(procesos, quantum=2, mostrar_graficos=False)
    _, tareas_srtf, metricas_srtf = ejecutar_srtf(procesos, mostrar_graficos=False)
    
    comparacion = comparar_algoritmos(metricas_rr, metricas_srtf)
    imprimir_comparacion(metricas_rr, metricas_srtf, comparacion)
    with open("resultados/comparacion.tsv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t")
        w.writerow(["metrica", "round_robin", "srtf", "mejor"])
        w.writerow(["tiempo_espera_promedio", metricas_rr["tiempo_espera_promedio"], 
                   metricas_srtf["tiempo_espera_promedio"], comparacion["algoritmo_mejor_espera"]])
        w.writerow(["turnaround_promedio", metricas_rr["turnaround_promedio"], 
                   metricas_srtf["turnaround_promedio"], comparacion["algoritmo_mejor_turnaround"]])
        w.writerow(["tiempo_respuesta_promedio", metricas_rr["tiempo_respuesta_promedio"], 
                   metricas_srtf["tiempo_respuesta_promedio"], comparacion["algoritmo_mejor_respuesta"]])
    
    print("✓ Comparación guardada en: resultados/comparacion.tsv")
    
    graficar_metricas_comparacion(metricas_rr, metricas_srtf, 
                                  guardar="resultados/comparacion_metricas.png")
    graficar_distribucion_tiempos(tareas_rr, tareas_srtf, 
                                  guardar="resultados/distribucion_tiempos.png")


def main():
    print("\n" + "="*60)
    print("  CPU SCHEDULER - Round Robin & SRTF")
    print("  Planificación de Procesos en Tiempo Real")
    print("="*60)
    
    print("\n⏳ Obteniendo procesos del sistema...")
    procesos = obtener_procesos()

    if not procesos:
        print("❌ No se encontraron procesos.")
        return

    print(f"✓ Procesos encontrados: {len(procesos)}")
    
    cpu_total = sum(p.get("cpu", 0) for p in procesos)
    cpu_promedio = cpu_total / len(procesos) if procesos else 0
    print(f"✓ Uso promedio de CPU: {cpu_promedio:.2f}%")
    print("\n" + "="*60)
    print("Seleccione el modo de ejecución:")
    print("  1) rr        - Solo Round Robin")
    print("  2) srtf      - Solo SRTF")
    print("  3) comparar  - Ejecutar ambos y comparar")
    print("  4) quantum   - Analizar impacto del quantum (q=1,2,4,8)")
    print("="*60)
    
    alg = input("\n> ").strip().lower()

    os.makedirs('resultados', exist_ok=True)
    guardar_meta_tsv({
        "timestamp": timestamp(),
        "total_procesos": len(procesos),
        "cpu_promedio": f"{cpu_promedio:.2f}%",
        "modo_ejecucion": alg
    }, filename="resultados/metadata.tsv")

    if alg == "rr" or alg == "1":
        ejecutar_round_robin(procesos)
        
    elif alg == "srtf" or alg == "2":
        ejecutar_srtf(procesos)
        
    elif alg == "comparar" or alg == "3" or alg == "comp":
        comparar_planificadores(procesos)
    
    elif alg == "quantum" or alg == "4" or alg == "q":
        analizar_impacto_quantum(procesos)

    else:
        print("\n❌ Opción no válida")
        return

    print("\n" + "="*60)
    print("✓ Ejecución completada exitosamente")
    print(f"✓ Timestamp: {timestamp()}")
    print(f"✓ Resultados guardados en: ./resultados/")
    print("="*60 + "\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n⚠️  Ejecución interrumpida por el usuario")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()