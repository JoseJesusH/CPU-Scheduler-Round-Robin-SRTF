def srtf(tareas):
    
    tareas_sim = [t.copy() for t in tareas] 
    timeline = []
    tiempo = 0

    while True:
        pendientes = [t for t in tareas_sim if t["remaining"] > 0]
        if not pendientes:
            break

        actual = min(pendientes, key=lambda x: x["remaining"])

        inicio = tiempo
        
        if actual["start"] is None:
             actual["start"] = inicio
             
        tiempo += 1 
        actual["remaining"] -= 1

        timeline.append({
            "pid": actual["pid"],
            "name": actual["name"],
            "start": inicio,
            "end": tiempo
        })

        if actual["remaining"] == 0:
            actual["completion"] = tiempo
            actual["waiting"] = actual["completion"] - actual["burst"] 
            
    tareas_terminadas = [t for t in tareas_sim if t["remaining"] == 0]

    return timeline, tareas_terminadas, None