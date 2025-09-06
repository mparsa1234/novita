import requests
import logging
from config import NOVITA_API_KEY, NOVITA_API_URL

# Set up logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def get_credit_balance():
    """
    Get credit balance from Novita API
    
    Returns:
        float: Credit balance or None if error occurs
    """
    try:
        headers = {
            'Authorization': f'Bearer {NOVITA_API_KEY}',
            'Content-Type': 'application/json'
        }
        
        response = requests.get(NOVITA_API_URL, headers=headers, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            credit_balance = data.get('credit_balance')
            logger.info(f"Successfully retrieved credit balance: {credit_balance}")
            return credit_balance
        else:
            logger.error(f"API request failed with status code: {response.status_code}")
            logger.error(f"Response: {response.text}")
            return None
            
    except requests.exceptions.RequestException as e:
        logger.error(f"Request error: {e}")
        return None
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        return None 