"""
Tests básicos para verificar el funcionamiento de los planificadores.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from planificadores.rr import round_robin
from planificadores.srtf import srtf
from utils.metricas import calcular_metricas


def test_round_robin_basico():
    """Test básico de Round Robin"""
    print("\n" + "="*50)
    print("TEST: Round Robin Básico")
    print("="*50)
    
    tareas = [
        {"pid": 1, "name": "P1", "burst": 5, "remaining": 5, "start": None, "completion": None, "waiting": 0},
        {"pid": 2, "name": "P2", "burst": 3, "remaining": 3, "start": None, "completion": None, "waiting": 0},
        {"pid": 3, "name": "P3", "burst": 8, "remaining": 8, "start": None, "completion": None, "waiting": 0},
    ]
    
    quantum = 2
    timeline, tareas_fin, _ = round_robin(tareas, quantum)
    
    print(f"✓ Tareas completadas: {len(tareas_fin)}")
    print(f"✓ Total eventos: {len(timeline)}")
    
    # Verificar que todas las tareas se completaron
    assert len(tareas_fin) == 3, "No se completaron todas las tareas"
    assert all(t["remaining"] == 0 for t in tareas_fin), "Tareas con burst restante"
    
    # Calcular métricas
    tiempo_total = max(t["completion"] for t in tareas_fin)
    metricas = calcular_metricas(tareas_fin, tiempo_total)
    
    print(f"✓ Tiempo total: {tiempo_total}")
    print(f"✓ Tiempo espera promedio: {metricas['tiempo_espera_promedio']}")
    print(f"✓ Turnaround promedio: {metricas['turnaround_promedio']}")
    
    print("✅ TEST PASADO\n")
    return True


def test_srtf_basico():
    """Test básico de SRTF"""
    print("\n" + "="*50)
    print("TEST: SRTF Básico")
    print("="*50)
    
    tareas = [
        {"pid": 1, "name": "P1", "burst": 5, "remaining": 5, "start": None, "completion": None, "waiting": 0},
        {"pid": 2, "name": "P2", "burst": 3, "remaining": 3, "start": None, "completion": None, "waiting": 0},
        {"pid": 3, "name": "P3", "burst": 8, "remaining": 8, "start": None, "completion": None, "waiting": 0},
    ]
    
    timeline, tareas_fin, _ = srtf(tareas)
    
    print(f"✓ Tareas completadas: {len(tareas_fin)}")
    print(f"✓ Total eventos: {len(timeline)}")
    
    # Verificar que todas las tareas se completaron
    assert len(tareas_fin) == 3, "No se completaron todas las tareas"
    assert all(t["remaining"] == 0 for t in tareas_fin), "Tareas con burst restante"
    
    # Calcular métricas
    tiempo_total = max(t["completion"] for t in tareas_fin)
    metricas = calcular_metricas(tareas_fin, tiempo_total)
    
    print(f"✓ Tiempo total: {tiempo_total}")
    print(f"✓ Tiempo espera promedio: {metricas['tiempo_espera_promedio']}")
    print(f"✓ Turnaround promedio: {metricas['turnaround_promedio']}")
    
    print("✅ TEST PASADO\n")
    return True


def test_comparacion():
    """Test de comparación entre algoritmos"""
    print("\n" + "="*50)
    print("TEST: Comparación RR vs SRTF")
    print("="*50)
    
    # Tareas idénticas para ambos algoritmos
    tareas_base = [
        {"pid": 1, "name": "P1", "burst": 6, "remaining": 6, "start": None, "completion": None, "waiting": 0},
        {"pid": 2, "name": "P2", "burst": 2, "remaining": 2, "start": None, "completion": None, "waiting": 0},
        {"pid": 3, "name": "P3", "burst": 8, "remaining": 8, "start": None, "completion": None, "waiting": 0},
        {"pid": 4, "name": "P4", "burst": 4, "remaining": 4, "start": None, "completion": None, "waiting": 0},
    ]
    
    # Round Robin
    tareas_rr = [t.copy() for t in tareas_base]
    _, tareas_fin_rr, _ = round_robin(tareas_rr, quantum=2)
    tiempo_total_rr = max(t["completion"] for t in tareas_fin_rr)
    metricas_rr = calcular_metricas(tareas_fin_rr, tiempo_total_rr)
    
    # SRTF
    tareas_srtf = [t.copy() for t in tareas_base]
    _, tareas_fin_srtf, _ = srtf(tareas_srtf)
    tiempo_total_srtf = max(t["completion"] for t in tareas_fin_srtf)
    metricas_srtf = calcular_metricas(tareas_fin_srtf, tiempo_total_srtf)
    
    print(f"\nRound Robin:")
    print(f"  • Tiempo espera promedio: {metricas_rr['tiempo_espera_promedio']}")
    print(f"  • Turnaround promedio: {metricas_rr['turnaround_promedio']}")
    
    print(f"\nSRTF:")
    print(f"  • Tiempo espera promedio: {metricas_srtf['tiempo_espera_promedio']}")
    print(f"  • Turnaround promedio: {metricas_srtf['turnaround_promedio']}")
    
    # SRTF generalmente tiene mejor tiempo de espera promedio
    print(f"\n✓ Diferencia en tiempo de espera: {abs(metricas_rr['tiempo_espera_promedio'] - metricas_srtf['tiempo_espera_promedio']):.2f}")
    
    print("✅ TEST PASADO\n")
    return True


def test_casos_extremos():
    """Test de casos extremos"""
    print("\n" + "="*50)
    print("TEST: Casos Extremos")
    print("="*50)
    
    # Test 1: Una sola tarea
    print("\n1. Una sola tarea:")
    tareas = [{"pid": 1, "name": "P1", "burst": 5, "remaining": 5, "start": None, "completion": None, "waiting": 0}]
    _, tareas_fin, _ = round_robin(tareas, quantum=2)
    assert len(tareas_fin) == 1
    assert tareas_fin[0]["completion"] == 5
    assert tareas_fin[0]["waiting"] == 0
    print("   ✓ Pasado")
    
    # Test 2: Burst = 1 para todas
    print("\n2. Burst mínimo (1) para todas:")
    tareas = [
        {"pid": i, "name": f"P{i}", "burst": 1, "remaining": 1, "start": None, "completion": None, "waiting": 0}
        for i in range(1, 6)
    ]
    _, tareas_fin, _ = round_robin(tareas, quantum=2)
    assert len(tareas_fin) == 5
    print("   ✓ Pasado")
    
    # Test 3: Tareas muy largas
    print("\n3. Tareas con burst largo:")
    tareas = [
        {"pid": 1, "name": "P1", "burst": 100, "remaining": 100, "start": None, "completion": None, "waiting": 0},
        {"pid": 2, "name": "P2", "burst": 1, "remaining": 1, "start": None, "completion": None, "waiting": 0},
    ]
    _, tareas_fin, _ = round_robin(tareas, quantum=5)
    assert len(tareas_fin) == 2
    assert any(t["pid"] == 2 and t["remaining"] == 0 for t in tareas_fin)
    print("   ✓ Pasado")
    
    print("\n✅ TODOS LOS TESTS DE CASOS EXTREMOS PASADOS\n")
    return True


def ejecutar_tests():
    """Ejecuta todos los tests"""
    print("\n" + "="*50)
    print("  EJECUTANDO SUITE DE TESTS")
    print("="*50)
    
    tests = [
        ("Round Robin Básico", test_round_robin_basico),
        ("SRTF Básico", test_srtf_basico),
        ("Comparación", test_comparacion),
        ("Casos Extremos", test_casos_extremos),
    ]
    
    resultados = []
    for nombre, test_func in tests:
        try:
            resultado = test_func()
            resultados.append((nombre, resultado))
        except Exception as e:
            print(f"❌ ERROR en {nombre}: {e}")
            resultados.append((nombre, False))
    
    # Resumen
    print("\n" + "="*50)
    print("  RESUMEN DE TESTS")
    print("="*50)
    
    exitosos = sum(1 for _, r in resultados if r)
    total = len(resultados)
    
    for nombre, resultado in resultados:
        simbolo = "✅" if resultado else "❌"
        print(f"{simbolo} {nombre}")
    
    print(f"\n{exitosos}/{total} tests exitosos")
    print("="*50 + "\n")
    
    return exitosos == total


if __name__ == "__main__":
    exito = ejecutar_tests()
    sys.exit(0 if exito else 1)
