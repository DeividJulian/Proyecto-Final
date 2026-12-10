#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Generador de Hoja de Vida simple - Deivid Julian Alvarado Moran
Formato limpio y profesional, estilo estándar
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm, cm
from reportlab.lib.colors import HexColor, white
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_JUSTIFY, TA_RIGHT
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    HRFlowable
)
import os

# Colores sobrios
DARK = HexColor("#1a2b3b")
MID = HexColor("#2d5f8d")
ACCENT = HexColor("#357a6b")
LIGHT = HexColor("#f0f4f8")
TEXT = HexColor("#2c3e50")
TEXT_LIGHT = HexColor("#5a6c7d")
BORDER = HexColor("#d0d8e0")


def crear_estilos():
    styles = getSampleStyleSheet()
    
    styles.add(ParagraphStyle(
        name='Nombre',
        parent=styles['Title'],
        fontName='Helvetica-Bold',
        fontSize=26,
        leading=32,
        textColor=DARK,
        spaceAfter=2,
        alignment=TA_CENTER,
    ))
    
    styles.add(ParagraphStyle(
        name='Titulo',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=13,
        leading=17,
        textColor=MID,
        spaceAfter=10,
        alignment=TA_CENTER,
    ))
    
    styles.add(ParagraphStyle(
        name='Seccion',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=16,
        textColor=DARK,
        spaceBefore=14,
        spaceAfter=6,
    ))
    
    styles.add(ParagraphStyle(
        name='Cuerpo',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=14,
        textColor=TEXT,
        spaceAfter=4,
        alignment=TA_JUSTIFY,
    ))
    
    styles.add(ParagraphStyle(
        name='Contacto',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=TEXT_LIGHT,
        spaceAfter=2,
        alignment=TA_CENTER,
    ))
    
    styles.add(ParagraphStyle(
        name='ItemTitulo',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=14,
        textColor=DARK,
        spaceAfter=1,
    ))
    
    styles.add(ParagraphStyle(
        name='ItemSub',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=9,
        leading=12,
        textColor=MID,
        spaceAfter=1,
    ))
    
    styles.add(ParagraphStyle(
        name='ItemDetalle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=TEXT,
        spaceAfter=5,
        leftIndent=12,
        bulletIndent=4,
    ))
    
    styles.add(ParagraphStyle(
        name='Habilidad',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=TEXT,
        spaceAfter=2,
        leftIndent=10,
    ))
    
    return styles


def build_cv():
    styles = crear_estilos()
    story = []
    
    # ===== ENCABEZADO =====
    story.append(Paragraph("DEIVID JULIÁN ALVARADO MORÁN", styles['Nombre']))
    story.append(Paragraph("Estudiante de Ingeniería de Software · 7º Semestre", styles['Titulo']))
    
    # Contacto
    contact = "📞 +57 323 315 71033    |    ✉️ deividjulianalvarado30@gmail.com    |    📍 Colombia"
    story.append(Paragraph(contact, styles['Contacto']))
    story.append(Spacer(1, 4))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceAfter=10))
    
    # ===== PERFIL =====
    story.append(Paragraph("PERFIL", styles['Seccion']))
    perfil = (
        "Estudiante de 7º semestre de Ingeniería de Software con foco en desarrollo web full-stack. "
        "He construido tres aplicaciones completas con Next.js, React, TypeScript y Tailwind CSS, "
        "desplegadas en producción en Vercel. Me interesa escribir código limpio, aprender "
        "nuevas tecnologías y resolver problemas reales. Busco prácticas profesionales o posición "
        "junior para seguir creciendo como desarrollador."
    )
    story.append(Paragraph(perfil, styles['Cuerpo']))
    
    # ===== EDUCACIÓN =====
    story.append(Paragraph("EDUCACIÓN", styles['Seccion']))
    story.append(Paragraph("Ingeniería de Software — 7º Semestre (en curso)", styles['ItemTitulo']))
    story.append(Paragraph("Universidad / Institución de Educación Superior", styles['ItemSub']))
    story.append(Paragraph(
        "Formación en desarrollo de software, arquitectura, bases de datos, metodologías ágiles, "
        "testing y despliegue. Énfasis en desarrollo web full-stack. Proyectos aplicando patrones "
        "de diseño, Clean Code y principios SOLID.",
        styles['ItemDetalle']
    ))
    
    # ===== HABILIDADES TÉCNICAS =====
    story.append(Paragraph("HABILIDADES TÉCNICAS", styles['Seccion']))
    
    hab_data = [
        ["Frontend", "React, Next.js, TypeScript, JavaScript (ES6+), HTML5, CSS3, Tailwind CSS"],
        ["Backend", "Node.js, API REST, Next.js API Routes, Server Components"],
        ["Herramientas", "Git, GitHub, Vercel, npm/yarn, VS Code, Chrome DevTools"],
        ["Bases de datos", "SQL (básico), Firebase, LocalStorage"],
        ["Metodologías", "Scrum/Kanban (básico), Control de versiones, Code Review, Debugging"],
        ["Idiomas", "Español (nativo), Inglés técnico (documentación)"],
    ]
    
    hab_table = Table(hab_data, colWidths=[30*mm, 160*mm])
    hab_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTNAME', (1, 0), (1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, -1), 9),
        ('TEXTCOLOR', (0, 0), (0, -1), DARK),
        ('TEXTCOLOR', (1, 0), (1, -1), TEXT),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('TOPPADDING', (0, 0), (-1, -1), 3),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 3),
        ('LEFTPADDING', (0, 0), (-1, -1), 4),
        ('LINEBELOW', (0, 0), (-1, -2), 0.4, BORDER),
    ]))
    story.append(hab_table)
    
    # ===== HABILIDADES BLANDAS =====
    story.append(Paragraph("HABILIDADES BLANDAS", styles['Seccion']))
    blandas = [
        "Perseverancia: mantengo el foco ante desafíos técnicos complejos.",
        "Creatividad: busco soluciones innovadoras y experiencias de usuario atractivas.",
        "Adaptabilidad: aprendo rápido nuevas tecnologías y me ajusto a cambios.",
        "Áreas de mejora: impaciencia ante bloqueos, perfeccionismo, autocrítica.",
    ]
    for b in blandas:
        story.append(Paragraph(f"• {b}", styles['Habilidad']))
    
    # ===== PROYECTOS =====
    story.append(Paragraph("PROYECTOS DESTACADOS", styles['Seccion']))
    
    proyectos = [
        ("Taller Maps — Mapa interactivo", 
         "Next.js, React, TypeScript, Tailwind, APIs de mapas",
         "App full-stack con SSR, geolocalización, marcadores personalizados y UI responsiva. Desplegada en Vercel.",
         "https://taller-maps.vercel.app/"),
        ("Portafolio personal interactivo",
         "Next.js 14, React, TypeScript, Tailwind, i18n (ES/EN)",
         "Navegación por mapa, línea de tiempo, sección proyectos, opiniones en video, modo claro/oscuro. Arquitectura modular.",
         "https://example-portfolio-xi.vercel.app/"),
        ("Taller Tiquete — Sistema de tickets",
         "Next.js, React, TypeScript, Tailwind, Formularios reactivos",
         "Creación, seguimiento y gestión de tickets con validación, estados y prioridades. Desplegado en Vercel.",
         "https://taller-tiquete.vercel.app/"),
    ]
    
    for titulo, tech, desc, link in proyectos:
        story.append(Paragraph(titulo, styles['ItemTitulo']))
        story.append(Paragraph(f"<i>Stack: {tech}</i>", styles['ItemSub']))
        story.append(Paragraph(desc, styles['ItemDetalle']))
        story.append(Paragraph(f"🔗 {link}", styles['ItemDetalle']))
        story.append(Spacer(1, 4))
    
    # ===== EXPERIENCIA =====
    story.append(Paragraph("EXPERIENCIA PRÁCTICA", styles['Seccion']))
    
    exp = [
        ("Desarrollo de proyectos full-stack académicos", "7º Semestre",
         "3 aplicaciones web end-to-end con stack moderno (Next.js, React, TS, Tailwind). "
         "Desde arquitectura hasta despliegue en Vercel. i18n, temas dinámicos, animaciones, accesibilidad."),
        ("Aprendizaje autodidacta continuo", "En curso",
         "Next.js 15 (App Router), Server Actions, React Server Components, TypeScript avanzado, "
         "Testing (Jest/Vitest), CI/CD. Documentación oficial, blogs técnicos, comunidades."),
    ]
    
    for titulo, periodo, desc in exp:
        story.append(Paragraph(f"{titulo} <font color='#5a6c7d'>({periodo})</font>", styles['ItemTitulo']))
        story.append(Paragraph(desc, styles['ItemDetalle']))
        story.append(Spacer(1, 4))
    
    # ===== INTERESES =====
    story.append(Paragraph("INTERESES", styles['Seccion']))
    intereses = [
        "Programación: retos algorítmicos, nuevas librerías, side projects.",
        "Videojuegos: análisis de UI/UX, gamificación, diseño de mecánicas.",
        "Música: estructura, ritmo, patrones aplicados a código y diseño.",
    ]
    for i in intereses:
        story.append(Paragraph(f"• {i}", styles['Habilidad']))
    
    story.append(Spacer(1, 8))
    story.append(HRFlowable(width="100%", thickness=0.5, color=BORDER, spaceAfter=6))
    
    story.append(Paragraph(
        "Disponible para: Prácticas profesionales · Junior Developer · Freelance · Open Source",
        ParagraphStyle('Disp', parent=styles['Cuerpo'], alignment=TA_CENTER,
                       textColor=MID, fontName='Helvetica-Bold', fontSize=10)
    ))
    story.append(Paragraph(
        "Referencias a solicitud · Portfolio online con proyectos en vivo",
        ParagraphStyle('Ref', parent=styles['Cuerpo'], alignment=TA_CENTER,
                       textColor=TEXT_LIGHT, fontSize=8)
    ))
    
    return story


def crear_pdf(output_path):
    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        leftMargin=20*mm,
        rightMargin=20*mm,
        topMargin=15*mm,
        bottomMargin=15*mm,
        title="Hoja de Vida - Deivid Julian Alvarado Moran",
        author="Deivid Julian Alvarado Moran",
        subject="CV Ingeniería de Software - 7º Semestre",
    )
    
    story = build_cv()
    doc.build(story)
    print(f"[OK] CV generado: {output_path}")


if __name__ == "__main__":
    output_file = os.path.join(os.path.dirname(__file__), "CV_Deivid_Julian_Alvarado_Moran.pdf")
    crear_pdf(output_file)