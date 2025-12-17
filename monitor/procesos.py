import psutil
import time
import math
import os
import random

def es_kernel_thread(p):
    try:
        if p.ppid() in {1, 2}:
            return True
        if not p.cmdline():
            return True

        nombre = p.name().lower()
        patrones = [
            "kworker", "ksoftirqd", "kthreadd", "cpuhp", "migration",
            "rcu_", "idle_inject", "writeback", "kswapd", "kcompactd",
            "khugepaged", "mm_percpu", "watchdog"
        ]
        return any(nombre.startswith(pref) for pref in patrones)
    except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError):
        return True

def obtener_procesos():
    mi_pid = os.getpid()    
    for p in psutil.process_iter():
        try: 
            p.cpu_percent()
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            pass

    time.sleep(1) 
    
    procesos = []
    for p in psutil.process_iter(["pid", "name"]):
        try:
            if p.pid != mi_pid and not es_kernel_thread(p):
                cpu = p.cpu_percent(interval=None)
                procesos.append({
                    "pid": p.pid,
                    "name": p.name(),
                    "cpu": cpu
                })
        except (psutil.NoSuchProcess, psutil.AccessDenied, AttributeError):
            continue
    return procesos

def crear_tareas(procesos, quantum=None, multiplicador=8):
    tareas = []
    for p in procesos:
        cpu_percent = p.get("cpu", 0.1)
        
        if cpu_percent < 0.5:
            burst = random.choice([1, 2])
        elif cpu_percent < 2:
            burst = random.randint(2, 4)
        elif cpu_percent < 5:
            burst = random.randint(3, 7)
        elif cpu_percent < 10:
            burst = max(5, math.ceil(cpu_percent * multiplicador / 10))
        else:
            burst = max(8, min(25, math.ceil(cpu_percent / 3) + random.randint(0, 3)))
        
        tarea = {
            "pid": p["pid"],
            "name": p["name"],
            "burst": burst,
            "remaining": burst,
            "completion": None,
            "start": None, 
            "waiting": 0,
            "cpu_percent": cpu_percent,
        }
        if quantum is not None:
             tarea["quantum"] = quantum
        
        tareas.append(tarea)
    
    return tareas, quantum