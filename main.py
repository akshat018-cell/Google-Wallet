import json
import time
import jwt  # pip install pyjwt
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend

# -------------------------------------------------------------------------
# Configuration
# -------------------------------------------------------------------------
KEY_FILE_PATH = 'key.json'
ISSUER_ID = "3388000000023042242"  # Replace with your actual Issuer ID if different

# -------------------------------------------------------------------------
# Authentication
# -------------------------------------------------------------------------
def load_service_account_key(filepath):
    """Loads the service account key from the JSON file."""
    try:
        with open(filepath, 'r') as f:
            key_data = json.load(f)
        return key_data
    except FileNotFoundError:
        print(f"Error: '{filepath}' not found. Please ensure the file exists.")
        exit(1)
    except json.JSONDecodeError:
        print(f"Error: '{filepath}' is not a valid JSON file.")
        exit(1)

# -------------------------------------------------------------------------
# Wallet Logic (Helpers)
# -------------------------------------------------------------------------
def get_wedding_class(issuer_id, class_id):
    """Defines the Class Template (Luxury Styling)."""
    return {
        "id": class_id,
        "reviewStatus": "UNDER_REVIEW",
        "hexBackgroundColor": "#800000",  # Royal Maroon
        "heroImage": {
            "sourceUri": {
                "uri": "https://images.unsplash.com/photo-1519741497674-611481863552?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80"
            },
            "contentDescription": {
                "defaultValue": {
                    "language": "en-US",
                    "value": "Wedding Banner"
                }
            }
        },
        "classTemplateInfo": {
            "cardTemplateOverride": {
                "cardRowTemplateInfos": [
                    {
                        "twoItems": {
                            "startItem": {
                                "firstValue": {
                                    "fields": [
                                        {
                                            "fieldPath": "object.textModulesData['guest_name']"
                                        }
                                    ]
                                }
                            },
                            "endItem": {
                                "firstValue": {
                                    "fields": [
                                        {
                                            "fieldPath": "object.textModulesData['table_no']"
                                        }
                                    ]
                                }
                            }
                        }
                    }
                ]
            }
        }
    }

def get_guest_object(issuer_id, class_id, object_id, guest_name, table_no):
    """Defines the Guest Object (Specific Data)."""
    return {
        "id": object_id,
        "classId": class_id,
        "logo": {
            "sourceUri": {
                "uri": "https://cdn-icons-png.flaticon.com/512/190/190675.png" 
            },
            "contentDescription": {
                "defaultValue": {
                    "language": "en-US",
                    "value": "Wedding Icon"
                }
            }
        },
        "cardTitle": {
            "defaultValue": {
                "language": "en-US",
                "value": "Wedding Invitation"
            }
        },
        "subheader": {
            "defaultValue": {
                "language": "en-US",
                "value": "Guest"
            }
        },
        "header": {
            "defaultValue": {
                "language": "en-US",
                "value": "Dec 25, 2025 • 6:00 PM"
            }
        },
        "textModulesData": [
            {
                "id": "guest_name",
                "header": "Guest Name",
                "body": guest_name
            },
            {
                "id": "table_no",
                "header": "Table Number",
                "body": str(table_no)
            }
        ],
        "locations": [
            {
                "kind": "walletobjects#latLongPoint",
                "latitude": 28.6139,
                "longitude": 77.2090
            }
        ]
    }

# -------------------------------------------------------------------------
# Main Logic
# -------------------------------------------------------------------------
def create_pass_link(issuer_id, guest_name, table_no):
    """Generates a signed JWT link for a Google Wallet Pass."""
    
    # Load credentials
    key_data = load_service_account_key(KEY_FILE_PATH)
    client_email = key_data.get('client_email')
    private_key_pem = key_data.get('private_key')

    if not client_email or not private_key_pem:
        print("Error: 'client_email' or 'private_key' missing in key file.")
        exit(1)

    # Define IDs
    class_id = f"{issuer_id}.wedding_v1"
    object_id = f"{issuer_id}.guest_{int(time.time())}"

    # 1. Define the Payload (GenericPass)
    payload = {
        "iss": client_email,
        "aud": "google",
        "typ": "savetowallet",
        "iat": int(time.time()),
        "payload": {
            "genericClasses": [
                get_wedding_class(issuer_id, class_id)
            ],
            "genericObjects": [
                get_guest_object(issuer_id, class_id, object_id, guest_name, table_no)
            ]
        }
    }

    # 2. Sign the JWT
    # Load the private key
    private_key = serialization.load_pem_private_key(
        private_key_pem.encode('utf-8'),
        password=None,
        backend=default_backend()
    )

    # Encode the JWT
    token = jwt.encode(
        payload,
        private_key,
        algorithm='RS256'
    )

    # 3. Return the final URL
    return f"https://pay.google.com/gp/v/save/{token}"

# -------------------------------------------------------------------------
# Execution
# -------------------------------------------------------------------------
if __name__ == "__main__":
    print("HELLO! The script is starting...")
    if ISSUER_ID == "REPLACE_ME":
        print("WARNING: Please replace 'ISSUER_ID' with your actual Issuer ID.")
    
    print("Generating Google Wallet Pass Link...")
    
    # Example Data
    link = create_pass_link(ISSUER_ID, "John Doe", "5")
    
    print("\nSuccess! Here is your Add to Wallet link:")
    print(link)
