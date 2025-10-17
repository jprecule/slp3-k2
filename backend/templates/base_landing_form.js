/**
 * JavaScript para plantilla base de landing page con formulario
 * Incluye validación, envío AJAX, tracking y funcionalidades avanzadas
 */

class LandingPageForm {
    constructor() {
        this.form = document.getElementById('leadForm');
        this.messageDiv = document.getElementById('message');
        this.isSubmitting = false;
        
        this.init();
    }
    
    init() {
        this.setupEventListeners();
        this.setupScrollEffects();
        this.setupFormValidation();
        this.setupAnalytics();
    }
    
    setupEventListeners() {
        // Envío del formulario
        this.form.addEventListener('submit', (e) => this.handleSubmit(e));
        
        // Validación en tiempo real
        const inputs = this.form.querySelectorAll('input');
        inputs.forEach(input => {
            input.addEventListener('blur', () => this.validateField(input));
            input.addEventListener('input', () => this.clearFieldError(input));
        });
        
        // Botón de reset
        const resetBtn = this.form.querySelector('.btn-borrar');
        resetBtn.addEventListener('click', () => this.handleReset());
        
        // Prevenir envío múltiple
        this.form.addEventListener('submit', (e) => {
            if (this.isSubmitting) {
                e.preventDefault();
                return false;
            }
        });
    }
    
    setupScrollEffects() {
        // Efecto de scroll en header
        const header = document.querySelector('.header');
        let lastScrollY = window.scrollY;
        
        window.addEventListener('scroll', () => {
            const currentScrollY = window.scrollY;
            
            if (currentScrollY > 100) {
                header.classList.add('scrolled');
            } else {
                header.classList.remove('scrolled');
            }
            
            lastScrollY = currentScrollY;
        });
        
        // Animación de elementos al hacer scroll
        this.setupScrollAnimations();
    }
    
    setupScrollAnimations() {
        const observerOptions = {
            threshold: 0.1,
            rootMargin: '0px 0px -50px 0px'
        };
        
        const observer = new IntersectionObserver((entries) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    entry.target.style.opacity = '1';
                    entry.target.style.transform = 'translateY(0)';
                }
            });
        }, observerOptions);
        
        // Observar elementos animables
        const animatedElements = document.querySelectorAll('.form-section, .hero-image, .banner-content');
        animatedElements.forEach(el => {
            el.style.opacity = '0';
            el.style.transform = 'translateY(30px)';
            el.style.transition = 'opacity 0.6s ease, transform 0.6s ease';
            observer.observe(el);
        });
    }
    
    setupFormValidation() {
        // Configurar validación personalizada
        this.validationRules = {
            nombre: {
                required: true,
                minLength: 2,
                pattern: /^[a-zA-ZáéíóúÁÉÍÓÚñÑ\s]+$/,
                message: 'El nombre debe tener al menos 2 caracteres y solo letras'
            },
            email: {
                required: true,
                pattern: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
                message: 'Por favor ingresa un email válido'
            }
        };
    }
    
    setupAnalytics() {
        // Configurar tracking de eventos
        this.trackEvent('page_view', {
            page: 'landing_page',
            timestamp: new Date().toISOString()
        });
        
        // Track de interacciones con formulario
        this.form.addEventListener('focusin', (e) => {
            if (e.target.tagName === 'INPUT') {
                this.trackEvent('form_field_focus', {
                    field: e.target.name,
                    timestamp: new Date().toISOString()
                });
            }
        });
    }
    
    async handleSubmit(e) {
        e.preventDefault();
        
        if (this.isSubmitting) return;
        
        this.isSubmitting = true;
        this.setSubmitButtonState(true);
        
        try {
            // Validar formulario completo
            const isValid = this.validateForm();
            if (!isValid) {
                this.showMessage('Por favor corrige los errores en el formulario', 'error');
                return;
            }
            
            // Recopilar datos
            const formData = this.collectFormData();
            
            // Track de intento de envío
            this.trackEvent('form_submit_attempt', {
                timestamp: new Date().toISOString(),
                form_data: this.sanitizeFormData(formData)
            });
            
            // Enviar datos
            const response = await this.submitForm(formData);
            
            if (response.success) {
                this.showMessage('¡Gracias! Te contactaremos pronto.', 'success');
                this.trackEvent('form_submit_success', {
                    timestamp: new Date().toISOString()
                });
                this.form.reset();
                this.clearAllFieldStates();
            } else {
                throw new Error(response.message || 'Error al enviar el formulario');
            }
            
        } catch (error) {
            console.error('Error submitting form:', error);
            this.showMessage('Hubo un error al enviar el formulario. Por favor intenta nuevamente.', 'error');
            this.trackEvent('form_submit_error', {
                error: error.message,
                timestamp: new Date().toISOString()
            });
        } finally {
            this.isSubmitting = false;
            this.setSubmitButtonState(false);
        }
    }
    
    validateForm() {
        let isValid = true;
        const inputs = this.form.querySelectorAll('input[required]');
        
        inputs.forEach(input => {
            if (!this.validateField(input)) {
                isValid = false;
            }
        });
        
        return isValid;
    }
    
    validateField(field) {
        const rules = this.validationRules[field.name];
        if (!rules) return true;
        
        const value = field.value.trim();
        let isValid = true;
        let errorMessage = '';
        
        // Validación requerida
        if (rules.required && !value) {
            isValid = false;
            errorMessage = 'Este campo es requerido';
        }
        
        // Validación de longitud mínima
        if (isValid && rules.minLength && value.length < rules.minLength) {
            isValid = false;
            errorMessage = rules.message;
        }
        
        // Validación de patrón
        if (isValid && rules.pattern && !rules.pattern.test(value)) {
            isValid = false;
            errorMessage = rules.message;
        }
        
        // Aplicar estado visual
        if (isValid) {
            this.setFieldSuccess(field);
        } else {
            this.setFieldError(field, errorMessage);
        }
        
        return isValid;
    }
    
    setFieldError(field, message) {
        field.classList.remove('success');
        field.classList.add('error');
        
        // Mostrar mensaje de error específico
        let errorDiv = field.parentNode.querySelector('.field-error');
        if (!errorDiv) {
            errorDiv = document.createElement('div');
            errorDiv.className = 'field-error';
            errorDiv.style.cssText = 'color: #e74c3c; font-size: 0.875rem; margin-top: 0.25rem;';
            field.parentNode.appendChild(errorDiv);
        }
        errorDiv.textContent = message;
    }
    
    setFieldSuccess(field) {
        field.classList.remove('error');
        field.classList.add('success');
        
        // Remover mensaje de error
        const errorDiv = field.parentNode.querySelector('.field-error');
        if (errorDiv) {
            errorDiv.remove();
        }
    }
    
    clearFieldError(field) {
        field.classList.remove('error');
        const errorDiv = field.parentNode.querySelector('.field-error');
        if (errorDiv) {
            errorDiv.remove();
        }
    }
    
    clearAllFieldStates() {
        const inputs = this.form.querySelectorAll('input');
        inputs.forEach(input => {
            input.classList.remove('error', 'success');
            const errorDiv = input.parentNode.querySelector('.field-error');
            if (errorDiv) {
                errorDiv.remove();
            }
        });
    }
    
    collectFormData() {
        const formData = new FormData(this.form);
        const data = {};
        
        for (let [key, value] of formData.entries()) {
            data[key] = value;
        }
        
        // Agregar metadatos
        data.timestamp = new Date().toISOString();
        data.userAgent = navigator.userAgent;
        data.referrer = document.referrer;
        data.url = window.location.href;
        
        return data;
    }
    
    sanitizeFormData(data) {
        // Remover datos sensibles para tracking
        const sanitized = { ...data };
        delete sanitized.email; // No trackear email por privacidad
        return sanitized;
    }
    
    async submitForm(data) {
        // Simular envío AJAX (reemplazar con endpoint real)
        return new Promise((resolve) => {
            setTimeout(() => {
                // Simular respuesta exitosa
                resolve({
                    success: true,
                    message: 'Formulario enviado correctamente'
                });
            }, 1000);
        });
        
        // Código real para envío AJAX:
        /*
        const response = await fetch(this.form.action || '/api/leads', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        return await response.json();
        */
    }
    
    handleReset() {
        this.clearAllFieldStates();
        this.hideMessage();
        this.trackEvent('form_reset', {
            timestamp: new Date().toISOString()
        });
    }
    
    setSubmitButtonState(isSubmitting) {
        const submitBtn = this.form.querySelector('.btn-enviar');
        if (isSubmitting) {
            submitBtn.textContent = 'Enviando...';
            submitBtn.disabled = true;
            submitBtn.style.opacity = '0.7';
        } else {
            submitBtn.textContent = '{{boton_enviar_text}}';
            submitBtn.disabled = false;
            submitBtn.style.opacity = '1';
        }
    }
    
    showMessage(text, type) {
        this.messageDiv.textContent = text;
        this.messageDiv.className = `message ${type}`;
        this.messageDiv.style.display = 'block';
        
        // Scroll hacia el mensaje
        this.messageDiv.scrollIntoView({ 
            behavior: 'smooth', 
            block: 'nearest' 
        });
        
        // Auto-hide después de 5 segundos
        setTimeout(() => {
            this.hideMessage();
        }, 5000);
    }
    
    hideMessage() {
        this.messageDiv.style.display = 'none';
    }
    
    trackEvent(eventName, data = {}) {
        // Implementar tracking con Google Analytics, Facebook Pixel, etc.
        if (typeof gtag !== 'undefined') {
            gtag('event', eventName, data);
        }
        
        if (typeof fbq !== 'undefined') {
            fbq('track', eventName, data);
        }
        
        // Log para debugging
        console.log('Event tracked:', eventName, data);
    }
}

// Utilidades adicionales
class FormUtils {
    static isValidEmail(email) {
        const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return emailRegex.test(email);
    }
    
    static formatPhoneNumber(phone) {
        // Formatear número de teléfono
        return phone.replace(/\D/g, '').replace(/(\d{3})(\d{3})(\d{4})/, '($1) $2-$3');
    }
    
    static debounce(func, wait) {
        let timeout;
        return function executedFunction(...args) {
            const later = () => {
                clearTimeout(timeout);
                func(...args);
            };
            clearTimeout(timeout);
            timeout = setTimeout(later, wait);
        };
    }
}

// Inicializar cuando el DOM esté listo
document.addEventListener('DOMContentLoaded', function() {
    // Verificar que el formulario existe
    if (document.getElementById('leadForm')) {
        new LandingPageForm();
    }
    
    // Configurar lazy loading de imágenes
    if ('IntersectionObserver' in window) {
        const imageObserver = new IntersectionObserver((entries, observer) => {
            entries.forEach(entry => {
                if (entry.isIntersecting) {
                    const img = entry.target;
                    img.src = img.dataset.src;
                    img.classList.remove('lazy');
                    observer.unobserve(img);
                }
            });
        });
        
        document.querySelectorAll('img[data-src]').forEach(img => {
            imageObserver.observe(img);
        });
    }
    
    // Configurar service worker para offline
    if ('serviceWorker' in navigator) {
        navigator.serviceWorker.register('/sw.js')
            .then(registration => {
                console.log('SW registered: ', registration);
            })
            .catch(registrationError => {
                console.log('SW registration failed: ', registrationError);
            });
    }
});

// Exportar para uso en módulos
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { LandingPageForm, FormUtils };
}
