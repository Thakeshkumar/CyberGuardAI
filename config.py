"""
CyberGuard AI - Configuration Module
Centralized configuration for the application
"""

# ============== WINDOW SETTINGS ==============
WINDOW_WIDTH = 1400
WINDOW_HEIGHT = 800
WINDOW_MIN_WIDTH = 1000
WINDOW_MIN_HEIGHT = 600
WINDOW_TITLE = "CyberGuard AI - Cybersecurity Assistant"

# ============== COLOR PALETTE ==============
COLORS = {
    # Background
    "bg_main": "#F7F3EC",
    "bg_card": "#FFFDF9",
    
    # Primary
    "primary": "#9A7445",
    "primary_hover": "#8A6839",
    "primary_light": "#E8DDD1",
    
    # Text
    "text_primary": "#2F2F2F",
    "text_secondary": "#777777",
    "text_light": "#AAAAAA",
    
    # Borders
    "border": "#DDD5C8",
    "border_light": "#F0EBE3",
    
    # Status
    "success": "#3B9B63",
    "success_light": "#E8F5E9",
    "warning": "#D99A32",
    "warning_light": "#FFF3E0",
    "danger": "#D9534F",
    "danger_light": "#FFEBEE",
    "info": "#4A90E2",
    "info_light": "#E3F2FD",
    
    # Sidebar
    "sidebar_bg": "#2F2F2F",
    "sidebar_hover": "#3F3F3F",
    "sidebar_active": "#9A7445",
    "sidebar_text": "#FFFFFF",
    
    # Special
    "divider": "#E8DDD1",
    "shadow": "#00000015",
}

# ============== TYPOGRAPHY ==============
FONTS = {
    "title_large": ("Segoe UI", 28, "bold"),
    "title": ("Segoe UI", 22, "bold"),
    "heading": ("Segoe UI", 16, "bold"),
    "subheading": ("Segoe UI", 14, "bold"),
    "body": ("Segoe UI", 12, "normal"),
    "body_small": ("Segoe UI", 11, "normal"),
    "caption": ("Segoe UI", 10, "normal"),
}

# ============== SPACING ==============
SPACING = {
    "xs": 4,
    "sm": 8,
    "md": 12,
    "lg": 16,
    "xl": 20,
    "xxl": 24,
    "xxxl": 32,
}

# ============== SIDEBAR ==============
SIDEBAR_WIDTH = 280
SIDEBAR_ICON_SIZE = 20

# ============== DEMO CREDENTIALS ==============
DEMO_USERS = {
    "thakesh": "password123",
    "arun": "password123",
    "admin": "admin123",
}

# ============== DEMO DATA ==============
DEMO_SECURITY_SCORE = 87
DEMO_TOTAL_SCANS = 128
DEMO_THREATS_DETECTED = 7
DEMO_SAFE_ITEMS = 121

DEMO_CYBER_TIPS = [
    "Never share your OTP, password or banking credentials with anyone.",
    "Use strong, unique passwords for each online account.",
    "Enable two-factor authentication whenever possible.",
    "Be cautious of suspicious emails requesting personal information.",
    "Keep your software and operating system updated regularly.",
    "Use a VPN when connecting to public WiFi networks.",
    "Verify sender identity before clicking links in emails.",
    "Create regular backups of your important data.",
    "Use password managers to securely store your passwords.",
    "Be aware of social engineering tactics and phishing attempts.",
]

# ============== ANIMATION SETTINGS ==============
ANIMATION_DURATION = 300  # milliseconds
HOVER_EFFECT_DURATION = 150
FADE_IN_DURATION = 500

# ============== API ENDPOINTS (for future backend) ==============
API_BASE_URL = "http://localhost:8000"
API_ENDPOINTS = {
    "url_scan": "/api/scan/url",
    "password_check": "/api/scan/password",
    "file_scan": "/api/scan/file",
    "email_analyze": "/api/scan/email",
    "scam_detect": "/api/scan/scam",
    "get_reports": "/api/reports",
    "get_history": "/api/history",
}

# ============== MOCK DATA ==============
MOCK_RECENT_ACTIVITIES = [
    {"type": "URL", "name": "Scanned example.com", "time": "2 minutes ago", "status": "SAFE"},
    {"type": "PASSWORD", "name": "Password checked", "time": "1 hour ago", "status": "SAFE"},
    {"type": "FILE", "name": "File scanned document.pdf", "time": "3 hours ago", "status": "WARNING"},
    {"type": "EMAIL", "name": "Email analyzed", "time": "5 hours ago", "status": "SAFE"},
    {"type": "SCAM", "name": "Scam message detected", "time": "1 day ago", "status": "THREAT"},
]
