from scraper import obtener_html
from parser import parsear_grilla
from xmltv import generar_xml

def main():
    html = obtener_html()
    programas = parsear_grilla(html)

    xml = generar_xml(programas)

    with open("epg.xml", "w", encoding="utf-8") as f:
        f.write(xml)

    print("EPG generado ✔")

if __name__ == "__main__":
    main()
