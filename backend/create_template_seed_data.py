#!/usr/bin/env python3
"""
Script para crear datos de ejemplo de plantillas
Ejecutar después de las migraciones de base de datos
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sqlalchemy.orm import Session
from src.app.database import SessionLocal
from src.app.domain.entities.template import Template, TemplateType, TemplateStatus
from src.app.domain.entities.template_variable import TemplateVariable, VariableType
from src.app.domain.entities.company import Company
import uuid

def create_template_seed_data():
    """Crear datos de ejemplo para plantillas"""
    
    db = SessionLocal()
    
    try:
        # Buscar la primera empresa
        company = db.query(Company).first()
        if not company:
            print("No se encontró ninguna empresa. Crear empresas primero.")
            return
        
        print(f"Creando plantilla de ejemplo para empresa: {company.name}")
        
        # Leer contenido de la plantilla base
        template_path = os.path.join(os.path.dirname(__file__), 'templates', 'base_landing_form.html')
        css_path = os.path.join(os.path.dirname(__file__), 'templates', 'base_landing_form.css')
        js_path = os.path.join(os.path.dirname(__file__), 'templates', 'base_landing_form.js')
        
        html_content = ""
        css_content = ""
        js_content = ""
        
        if os.path.exists(template_path):
            with open(template_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
        
        if os.path.exists(css_path):
            with open(css_path, 'r', encoding='utf-8') as f:
                css_content = f.read()
        
        if os.path.exists(js_path):
            with open(js_path, 'r', encoding='utf-8') as f:
                js_content = f.read()
        
        # Crear plantilla de ejemplo
        template = Template(
            id=uuid.uuid4(),
            company_id=company.id,
            name="Landing Page con Formulario",
            description="Plantilla base para landing pages con formulario de captura de leads. Incluye 10 zonas personalizables según el diseño especificado.",
            template_type=TemplateType.LANDING_PAGE,
            html_content=html_content,
            css_content=css_content,
            js_content=js_content,
            variables={
                "page_title": "Mi Landing Page",
                "favicon": "/assets/favicon.ico",
                "og_preview": "/assets/og-preview.jpg",
                "banner": "/assets/banner.jpg",
                "hero_image": "/assets/hero.jpg",
                "fondo": "/assets/background.jpg",
                "cta_color": "#f59e0b",
                "boton_enviar_color": "#10b981",
                "boton_borrar_color": "#ef4444",
                "logo": "/assets/logo.png",
                "footer_bg": "#1f2937",
                "logo_alt_text": "Mi Empresa",
                "banner_text": "¡Descubre nuestro producto!",
                "texto_bajada_1": "Únete a miles de usuarios satisfechos",
                "texto_bajada_2": "Obtén acceso inmediato a todas las funcionalidades",
                "boton_enviar_text": "Enviar",
                "boton_borrar_text": "Limpiar",
                "cta_text": "¡No esperes más!",
                "pie_pagina_text": "© 2024 Mi Empresa. Todos los derechos reservados.",
                "custom_js": "",
                "primary_color": "#3b82f6",
                "secondary_color": "#64748b",
                "font_family": "Inter, Arial, sans-serif",
                "nombre_empresa": "Mi Empresa",
                "form_action": "/api/leads",
                "analytics_code": "",
                "caratula_envio": "/assets/confirmation.jpg"
            },
            preview_image="/assets/template-preview.jpg",
            is_active=True,
            status=TemplateStatus.PUBLISHED
        )
        
        db.add(template)
        db.commit()
        db.refresh(template)
        
        print(f"Plantilla creada con ID: {template.id}")
        
        # Crear variables de ejemplo
        variables_data = [
            {
                "variable_name": "{{page_title}}",
                "variable_type": VariableType.TEXT,
                "default_value": "Mi Landing Page",
                "is_required": True,
                "placeholder": "Título de la página"
            },
            {
                "variable_name": "{{logo}}",
                "variable_type": VariableType.IMAGE,
                "default_value": "/assets/logo.png",
                "is_required": True,
                "placeholder": "URL del logo"
            },
            {
                "variable_name": "{{banner_text}}",
                "variable_type": VariableType.TEXT,
                "default_value": "¡Descubre nuestro producto!",
                "is_required": True,
                "placeholder": "Texto del banner principal"
            },
            {
                "variable_name": "{{primary_color}}",
                "variable_type": VariableType.COLOR,
                "default_value": "#3b82f6",
                "is_required": False,
                "placeholder": "Color primario"
            },
            {
                "variable_name": "{{boton_enviar_color}}",
                "variable_type": VariableType.COLOR,
                "default_value": "#10b981",
                "is_required": False,
                "placeholder": "Color del botón enviar"
            },
            {
                "variable_name": "{{nombre_empresa}}",
                "variable_type": VariableType.TEXT,
                "default_value": "Mi Empresa",
                "is_required": True,
                "placeholder": "Nombre de la empresa"
            },
            {
                "variable_name": "{{form_action}}",
                "variable_type": VariableType.URL,
                "default_value": "/api/leads",
                "is_required": True,
                "placeholder": "URL de envío del formulario"
            }
        ]
        
        for var_data in variables_data:
            variable = TemplateVariable(
                id=uuid.uuid4(),
                template_id=template.id,
                **var_data
            )
            db.add(variable)
        
        db.commit()
        
        print(f"Creadas {len(variables_data)} variables para la plantilla")
        print("✅ Datos de ejemplo creados exitosamente")
        
    except Exception as e:
        print(f"❌ Error creando datos de ejemplo: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    create_template_seed_data()
