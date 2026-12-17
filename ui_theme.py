""" Tokens de diseño y configuracion de tema para CustomTkinter """

import customtkinter as ctk

ctk.set_appearance_mode("system")
ctk.set_default_color_theme("blue")

# Paleta (light, dark)
PRIMARY = ("#2563EB", "#3B82F6")
PRIMARY_H = ("#1D4ED8", "#2563EB")
SUCCESS = ("#16A34A", "#22C55E")
WARNING = ("#D97706", "#F59E0B")
DANGER = ("#DC2626", "#EF4444")
TEXT = ("#1F2937", "#E5E7EB")
TEXT_MUTED = ("#6B7280", "#9CA3AF")
SURFACE = ("#FFFFFF", "#24282F")
APP_BG = ("#F5F7FA", "#1A1D23")
BORDER = ("#E5E7EB", "#3F414C")

FONT_FAMILY = ("Segoe UI", "Roboto", "Helvetica")
TITLE = ("Segoe UI", 22, "bold")
SECTION = ("Segoe UI", 15, "bold")
LABEL = ("Segoe UI", 14, "bold")
INPUT = ("Segoe UI", 13)
BUTTON = ("Segoe UI", 14, "bold")

CORNER_R = 10
PAD = 16
GAP = 12
MIN_W, MIN_H = 900, 640

BTN_STYLE = {
    "primary": {"fg_color": PRIMARY, "hover_color": PRIMARY_H},
    "success": {"fg_color": SUCCESS, "hover_color": ("#15803D", "#15803D")},
    "warning": {"fg_color": WARNING, "hover_color": ("#B45309", "#B45309")},
    "danger": {"fg_color": DANGER, "hover_color": ("#B91C1C", "#B91C1C")},
}