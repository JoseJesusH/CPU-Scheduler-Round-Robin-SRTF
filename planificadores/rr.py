from collections import deque

def round_robin(tareas, quantum):    
    cola = deque([t.copy() for t in tareas])
    timeline = []
    tiempo = 0
    tareas_terminadas = []

    while cola:
        t = cola.popleft()
        
        ejecutar = min(quantum, t["remaining"])
        inicio = tiempo
        
        if t["start"] is None:
            t["start"] = inicio
            
        tiempo += ejecutar
        t["remaining"] -= ejecutar

        timeline.append({
            "pid": t["pid"],
            "name": t["name"],
            "start": inicio,
            "end": tiempo,
            "exec": ejecutar 
        })

        if t["remaining"] == 0:
            t["completion"] = tiempo
            t["waiting"] = t["completion"] - t["burst"]
            tareas_terminadas.append(t)
        else:
            cola.append(t)

    return timeline, tareas_terminadas, None