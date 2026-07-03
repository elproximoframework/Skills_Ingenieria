from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib import colors

def create_news_pdf(filename):
    doc = SimpleDocTemplate(filename, pagesize=letter)
    styles = getSampleStyleSheet()
    
    # Custom styles
    title_style = ParagraphStyle(
        'MainTitle',
        parent=styles['Title'],
        fontSize=24,
        spaceAfter=30,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1A237E")
    )
    
    section_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontSize=16,
        spaceBefore=20,
        spaceAfter=10,
        textColor=colors.HexColor("#0D47A1"),
        borderPadding=5,
        borderWidth=0,
        backColor=colors.HexColor("#E3F2FD")
    )
    
    body_style = ParagraphStyle(
        'BodyText',
        parent=styles['Normal'],
        fontSize=11,
        leading=14,
        alignment=TA_JUSTIFY,
        spaceAfter=10
    )

    story = []

    # Title
    story.append(Paragraph("Resumen de Noticias - 16 de Marzo de 2026", title_style))
    story.append(Spacer(1, 12))

    # International Section
    story.append(Paragraph("Ámbito Internacional", section_style))
    intl_news = [
        "<b>Guerra en Irán:</b> El conflicto entra en su decimoséptimo día con informes de ataques por parte de Estados Unidos e Israel. El expresidente Donald Trump ha solicitado asistencia internacional para la seguridad del Estrecho de Ormuz.",
        "<b>Economía Global:</b> El precio del petróleo Brent ha superado la barrera de los 100 dólares por barril debido a la inestabilidad en Oriente Medio.",
        "<b>Líbano:</b> Se informa del despliegue de tropas israelíes en territorio libanés.",
        "<b>Unión Europea:</b> Los ministros de Asuntos Exteriores debaten un préstamo de 90.000 millones de euros para Ucrania, actualmente vetado por Hungría."
    ]
    for news in intl_news:
        story.append(Paragraph(f"• {news}", body_style))

    # Spain Section
    story.append(Paragraph("Noticias de España", section_style))
    spain_news = [
        "<b>Casa Real:</b> El Rey Felipe VI ha reconocido públicamente la existencia de 'mucho abuso y controversias éticas' durante la Conquista de América.",
        "<b>Infraestructura:</b> Adif anuncia retrasos en la reapertura total de la línea de alta velocidad Madrid-Málaga, prevista ahora para finales de abril.",
        "<b>Sociedad:</b> Se investiga un posible caso de violencia machista tras un asesinato en Huesca.",
        "<b>Política:</b> Los partidos Sumar, Podemos e IU analizan cambios estratégicos tras resultados electorales calificados como 'nefastos' en Castilla y León."
    ]
    for news in spain_news:
        story.append(Paragraph(f"• {news}", body_style))

    # Other Highlights Section
    story.append(Paragraph("Otras Noticias Destacadas", section_style))
    other_news = [
        "<b>México:</b> Día de descanso oficial por el natalicio de Benito Juárez.",
        "<b>Energía:</b> Rusia y Kenia exploran proyectos conjuntos en energía nuclear.",
        "<b>Diplomacia:</b> El presidente alemán, Frank-Walter Steinmeier, realiza su primera visita oficial a Panamá centrada en el Canal.",
        "<b>Deportes:</b> Todo listo para el Mundial de Atletismo en pista cubierta 2026 en Polonia.",
        "<b>Cultura:</b> Éxito de convocatoria en el Mundial de la Hamburguesa en Mendoza, Argentina."
    ]
    for news in other_news:
        story.append(Paragraph(f"• {news}", body_style))

    # Footer
    story.append(Spacer(1, 50))
    footer_text = "<i>Generado automáticamente por Antigravity AI - 16/03/2026</i>"
    story.append(Paragraph(footer_text, ParagraphStyle('Footer', parent=styles['Normal'], alignment=TA_CENTER, fontSize=8, textColor=colors.grey)))

    # Build the PDF
    doc.build(story)
    print(f"PDF '{filename}' creado con éxito.")

if __name__ == "__main__":
    create_news_pdf("noticias_16_marzo_2026.pdf")
