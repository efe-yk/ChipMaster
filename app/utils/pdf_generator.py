from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from datetime import datetime

def generate_invoice_pdf(order, output_path):
    doc = SimpleDocTemplate(output_path, pagesize=letter)
    elements = []
    styles = getSampleStyleSheet()
    
    # Title
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        spaceAfter=30
    )
    elements.append(Paragraph(f"Invoice #{order.id}", title_style))
    
    # Order Details
    order_data = [
        ['Order Date:', order.created_at.strftime('%Y-%m-%d %H:%M:%S')],
        ['Status:', order.status],
        ['Payment Method:', order.payment_method],
        ['Delivery Address:', order.delivery_address],
        ['Billing Address:', order.billing_address]
    ]
    
    order_table = Table(order_data, colWidths=[2*inch, 4*inch])
    order_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
    ]))
    elements.append(order_table)
    elements.append(Spacer(1, 20))
    
    # Order Items
    items_data = [['Product', 'Quantity', 'Unit Price', 'Total']]
    for item in order.order_items:
        items_data.append([
            item.product.name,
            str(item.quantity),
            f"${item.unit_price}",
            f"${item.total_price}"
        ])
    
    items_table = Table(items_data, colWidths=[3*inch, inch, inch, inch])
    items_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 12),
        ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
        ('TEXTCOLOR', (0, 1), (-1, -1), colors.black),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 10),
        ('GRID', (0, 0), (-1, -1), 1, colors.black)
    ]))
    elements.append(items_table)
    elements.append(Spacer(1, 20))
    
    # Total
    total_data = [
        ['Subtotal:', f"${order.total_price}"],
        ['Tax:', f"${order.total_price * 0.18}"],
        ['Total:', f"${order.total_price * 1.18}"]
    ]
    
    total_table = Table(total_data, colWidths=[4*inch, inch])
    total_table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 12),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 12),
    ]))
    elements.append(total_table)
    
    # Generate PDF
    doc.build(elements) 