from datetime import datetime

def generar_xml(programas):
    xml = ['<?xml version="1.0" encoding="UTF-8"?>']
    xml.append('<tv>')

    for p in programas:
        xml.append(f'''
        <programme start="{p['start']}" stop="{p['stop']}" channel="{p['channel']}">
            <title>{p['title']}</title>
        </programme>
        ''')

    xml.append('</tv>')

    return "\n".join(xml)
