# Google Wallet Pass Generator

A Python script to generate "Add to Google Wallet" links for Wedding Invitation Passes.

## Features
- 🎨 Luxury styling with Royal Maroon background
- 🖼️ Hero image and custom logo support
- 📍 Geo-fencing capabilities
- 🔐 Secure JWT-based authentication

## Setup

### Prerequisites
- Python 3.7+
- Google Cloud Service Account with Google Wallet API enabled

### Installation

1. Clone the repository:
```bash
git clone https://github.com/akshat018-cell/Google-Wallet.git
cd Google-Wallet
```

2. Install dependencies:
```bash
pip install pyjwt cryptography google-auth
```

3. Add your service account key:
   - Download your `key.json` from Google Cloud Console
   - Place it in the project root directory
   - **IMPORTANT**: Never commit `key.json` to version control

4. Update the Issuer ID:
   - Open `main.py`
   - Replace the `ISSUER_ID` value with your actual Issuer ID from Google Pay Console

## Usage

Run the script:
```bash
python main.py
```

The script will generate a Google Wallet link that you can share with guests.

## Configuration

### Customize the Pass
Edit the following functions in `main.py`:

- `get_wedding_class()`: Modify background color, hero image, and logo
- `get_guest_object()`: Update event details, date/time, and location

### Example Output
```
https://pay.google.com/gp/v/save/{JWT_TOKEN}
```

## Security Notes
- ⚠️ Keep `key.json` secure and never commit it to version control
- ✅ The `.gitignore` file is configured to exclude `key.json`
- 🔒 Use environment variables for production deployments

## License
MIT License
