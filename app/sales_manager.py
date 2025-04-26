from flask_mail import Message
from datetime import datetime

if refund.status == 'approved':
    # Send email notification
    msg = Message(
        f"Refund Approved - Order #{refund.order_id}",
        recipients=[refund.order.user.email]
    )
    msg.body = f"""
    Hello {refund.order.user.username},
    
    Your refund request for Order #{refund.order_id} has been approved.
    
    Refund Details:
    - Order ID: {refund.order_id}
    - Refund Amount: ${refund.amount}
    - Refund Method: {refund.refund_method}
    - Refund Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
    - Reason: {refund.reason}
    
    The refund will be processed according to your selected refund method.
    Please allow 3-5 business days for the amount to reflect in your account.
    
    If you have any questions, please contact our customer support.
    
    Thank you for your patience.
    """
    
    html = f"""
    <html>
        <body>
            <h2>Hello {refund.order.user.username},</h2>
            <p>Your refund request for Order #{refund.order_id} has been approved.</p>
            
            <h3>Refund Details:</h3>
            <ul>
                <li><strong>Order ID:</strong> {refund.order_id}</li>
                <li><strong>Refund Amount:</strong> ${refund.amount}</li>
                <li><strong>Refund Method:</strong> {refund.refund_method}</li>
                <li><strong>Refund Date:</strong> {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</li>
                <li><strong>Reason:</strong> {refund.reason}</li>
            </ul>
            
            <p>The refund will be processed according to your selected refund method.</p>
            <p>Please allow 3-5 business days for the amount to reflect in your account.</p>
            
            <p>If you have any questions, please contact our customer support.</p>
            <p>Thank you for your patience.</p>
        </body>
    </html>
    """
    
    msg.html = html
    mail.send(msg) 