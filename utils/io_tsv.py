import os
import csv
from datetime import datetime


def asegurar_data_folder():
    os.makedirs('data', exist_ok=True)


def guardar_tareas_tsv(tareas_rr, tareas_srtf, filename='data/resultados_tareas.tsv'):
    asegurar_data_folder()
    header = ['algoritmo', 'pid', 'name', 'burst', 'waiting', 'start', 'completion']
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter='\t')
        writer.writerow(header)
        for t in tareas_rr:
            writer.writerow(['RR', t.get('pid'), t.get('name'), t.get('burst'), t.get('waiting'), t.get('start'), t.get('completion')])
        for t in tareas_srtf:
            writer.writerow(['SRTF', t.get('pid'), t.get('name'), t.get('burst'), t.get('waiting'), t.get('start'), t.get('completion')])


def guardar_timeline_tsv(timeline_rr, timeline_srtf, filename='data/resultados_timeline.tsv'):
    asegurar_data_folder()
    header = ['algoritmo', 'pid', 'name', 'start', 'end', 'exec']
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter='\t')
        writer.writerow(header)
        for b in timeline_rr:
            writer.writerow(['RR', b.get('pid'), b.get('name'), b.get('start'), b.get('end'), b.get('exec', b.get('end') - b.get('start'))])
        for b in timeline_srtf:
            writer.writerow(['SRTF', b.get('pid'), b.get('name'), b.get('start'), b.get('end'), b.get('exec', b.get('end') - b.get('start'))])


def guardar_meta_tsv(info, filename='data/meta.tsv'):
    asegurar_data_folder()
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f, delimiter='\t')
        writer.writerow(['key', 'value'])
        for k, v in info.items():
            writer.writerow([k, v])


def timestamp():
    return datetime.now().isoformat(sep=' ', timespec='seconds')
