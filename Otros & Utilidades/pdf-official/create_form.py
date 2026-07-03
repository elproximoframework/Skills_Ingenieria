from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors

def create_fillable_pdf(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    
    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 750, "Formulario de Registro de Usuario")
    
    c.setFont("Helvetica", 12)
    c.drawString(100, 720, "Por favor, rellene los siguientes campos:")
    
    # Form Fields labels
    c.drawString(100, 680, "Nombre:")
    c.drawString(100, 650, "Email:")
    c.drawString(100, 620, "¿Eres mayor de edad?")
    
    # Interactive Form Fields
    form = c.acroForm
    
    # Text Field for Name
    form.textfield(name='nombre', tooltip='Tu nombre completo',
                   x=200, y=675, width=200, height=20,
                   borderColor=colors.black, fillColor=colors.lightgrey,
                   textColor=colors.blue, forceBorder=True)
    
    # Text Field for Email
    form.textfield(name='email', tooltip='Tu correo electrónico',
                   x=200, y=645, width=200, height=20,
                   borderColor=colors.black, fillColor=colors.lightgrey,
                   textColor=colors.blue, forceBorder=True)
    
    # Checkbox
    form.checkbox(name='mayor_edad', tooltip='Confirmar edad',
                  x=230, y=615, buttonStyle='check',
                  borderColor=colors.black, fillColor=colors.lightgrey,
                  textColor=colors.red, forceBorder=True)
    
    c.save()
    print(f"Formulario PDF interactivo '{filename}' creado.")

if __name__ == "__main__":
    create_fillable_pdf("formulario_interactivo.pdf")
