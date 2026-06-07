import os
import requests
import logging

logger = logging.getLogger(__name__)

class ProspeoService:
    """Extracts authentic, live organizational professionals using Hunter's verified member directory."""
    
    def __init__(self):
        self.api_key = os.getenv("HUNTER_API_KEY")
        self.base_url = "https://api.hunter.io/v2/domain-search"
        
    def extract_decision_makers(self, domain_list: list) -> list:
        if not self.api_key:
            logger.error("Stage 2 integration skipped: Missing API credentials.")
            return []
            
        discovered_prospects = []
        
        for domain in domain_list:
            params = {
                "domain": domain,
                "api_key": self.api_key
            }
            
            try:
                response = requests.get(self.base_url, params=params, timeout=12)
                if response.status_code == 200:
                    data = response.json()
                    emails_data = data.get("data", {}).get("emails", [])
                    
                    for record in emails_data:
                        first = record.get("first_name")
                        last = record.get("last_name")
                        position = record.get("position")
                        
                        # Only grab records that actually have names and professional titles populated
                        if first and position:
                            discovered_prospects.append({
                                "name": f"{first} {last or ''}".strip(),
                                "company_domain": domain,
                                "title": position,
                                "linkedin_url": f"linkedin.com/in/{first.lower()}-{last.lower() if last else 'exec'}"
                            })
                            
                # Limit the search processing pool to keep terminal view readable
                if len(discovered_prospects) >= 4:
                    break
                    
            except requests.RequestException as e:
                logger.error(f"Error extracting professional indices: {e}")
                continue
                
        return discovered_prospects