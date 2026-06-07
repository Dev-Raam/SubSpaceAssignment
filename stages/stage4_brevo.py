import os
import requests
import logging

logger = logging.getLogger(__name__)

class BrevoService:
    """Manages secure delivery execution loops utilizing Brevo SMTP core channels."""
    
    def __init__(self):
        self.api_key = os.getenv("BREVO_API_KEY")
        self.base_url = "https://api.brevo.com/v3/smtp/email"
        
    def dispatch_outreach_campaign(self, verified_targets: list, sender_identity: dict) -> None:
        if not self.api_key:
            logger.error("Brevo delivery failed: Absolute token configuration required.")
            return
            
        headers = {
            "api-key": self.api_key,
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        for target in verified_targets:
            recipient_email = target.get("email")
            if not recipient_email:
                continue
                
            payload = {
                "sender": sender_identity,
                "to": [{"email": recipient_email, "name": target.get("name", "Executive")}],
                "subject": f"Inquiry regarding infrastructure operations at {target.get('company_domain')}",
                "htmlContent": f"""
                    <p>Hi {target.get('name', 'Team')},</p>
                    <p>I am reaching out regarding your alignment as <strong>{target.get('title', 'Leader')}</strong> at {target.get('company_domain')}.</p>
                    <p>We are optimizing programmatic data operations within your sector and wanted to evaluate how you manage tracking bottlenecks.</p>
                    <p>Regards,<br>{sender_identity.get('name')}</p>
                """
            }
            
            try:
                res = requests.post(self.base_url, json=payload, headers=headers, timeout=10)
                if res.status_code in [200, 201]:
                    logger.info(f"Target distribution confirmed for: {recipient_email}")
                else:
                    logger.warning(f"Delivery refusal context for {recipient_email}: {res.text}")
            except requests.RequestException as e:
                logger.critical(f"System failure connecting to Brevo SMTP servers: {e}")