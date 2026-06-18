"""
Glassmorphism Theme Configuration for Desimorph
"""

# Colors
class Colors:
    # Backgrounds
    BG_DARK = ("#f8fafc", "#0f172a")          # Light gray / Deep cosmic blue
    BG_CARD = ("#ffffff", "#1e293b")          # Pure white / Dark slate card
    BG_SIDEBAR = ("#f1f5f9", "#020617")       # Light blue-gray / Almost black
    
    # Accents
    PRIMARY = ("#3b82f6", "#3b82f6")          # Bright blue
    SECONDARY = ("#8b5cf6", "#8b5cf6")        # Deep purple/violet
    SUCCESS = ("#10b981", "#10b981")          # Emerald green
    DANGER = ("#ef4444", "#ef4444")           # Soft red
    
    # Glass effects
    GLASS_BG = ("#ffffff66", "#1e293b")
    GLASS_BORDER = ("#cbd5e1", "#475569")
    HIGHLIGHT = ("#3b82f6", "#ffffff")
    
    # Text
    TEXT_MAIN = ("#1e293b", "#f8f9fa")
    TEXT_DIM = ("#64748b", "#94a3b8")

# UI Settings
class ThemeSettings:
    CORNER_RADIUS = 15
    BORDER_WIDTH = 1
    CARD_PADDING = 15
    FONT_FAMILY = "Inter, Segoe UI, sans-serif"
