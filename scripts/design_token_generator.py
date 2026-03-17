#!/usr/bin/env python3
"""
Design Token Generator — Senior UI/UX Skill
Gera design tokens completos a partir de uma cor brand.
Formatos: json, css, scss, tailwind

Uso:
  python design_token_generator.py "#0066CC" modern css
  python design_token_generator.py "#0066CC" brutalist tailwind
"""

import json
import sys
import colorsys
from typing import Dict, List, Tuple


class DesignTokenGenerator:
    def __init__(self):
        self.base_unit = 8
        self.type_scale_ratio = 1.25  # Major third
        self.base_font_size = 16

    def generate(self, brand_color: str = "#0066CC", style: str = "modern") -> Dict:
        return {
            "meta": {"version": "2.0.0", "style": style, "brand": brand_color},
            "colors": self._colors(brand_color),
            "typography": self._typography(style),
            "spacing": self._spacing(),
            "sizing": self._sizing(),
            "borders": self._borders(style),
            "shadows": self._shadows(style),
            "animation": self._animation(),
            "breakpoints": self._breakpoints(),
            "zIndex": self._z_index(),
        }

    # ── Colors ──────────────────────────────────────────────

    def _colors(self, brand: str) -> Dict:
        return {
            "primary": self._color_scale(brand),
            "secondary": self._color_scale(self._shift_hue(brand, 180)),
            "accent": self._color_scale(self._shift_hue(brand, 30)),
            "neutral": {
                "50": "#FAFAFA", "100": "#F4F4F5", "200": "#E4E4E7",
                "300": "#D4D4D8", "400": "#A1A1AA", "500": "#71717A",
                "600": "#52525B", "700": "#3F3F46", "800": "#27272A",
                "900": "#18181B", "950": "#09090B",
            },
            "semantic": {
                "success": {"DEFAULT": "#10B981", "light": "#D1FAE5", "dark": "#059669"},
                "warning": {"DEFAULT": "#F59E0B", "light": "#FEF3C7", "dark": "#D97706"},
                "error": {"DEFAULT": "#EF4444", "light": "#FEE2E2", "dark": "#DC2626"},
                "info": {"DEFAULT": "#3B82F6", "light": "#DBEAFE", "dark": "#2563EB"},
            },
            "surface": {
                "background": "#FFFFFF",
                "foreground": "#09090B",
                "card": "#FFFFFF",
                "cardForeground": "#09090B",
                "muted": "#F4F4F5",
                "mutedForeground": "#71717A",
                "border": "#E4E4E7",
                "ring": brand,
            },
            "dark": {
                "background": "#09090B",
                "foreground": "#FAFAFA",
                "card": "#18181B",
                "cardForeground": "#FAFAFA",
                "muted": "#27272A",
                "mutedForeground": "#A1A1AA",
                "border": "#27272A",
                "ring": self._lighten(brand, 0.2),
            },
        }

    def _color_scale(self, base: str) -> Dict:
        rgb = self._hex_to_rgb(base)
        h, s, v = colorsys.rgb_to_hsv(*(c / 255 for c in rgb))
        scale = {}
        for step in [50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950]:
            t = step / 1000
            new_s = s * (0.15 + 0.85 * t)
            new_v = max(0.1, 1.0 - t * 0.85)
            r, g, b = colorsys.hsv_to_rgb(h, min(1, new_s), new_v)
            scale[str(step)] = self._rgb_to_hex((int(r * 255), int(g * 255), int(b * 255)))
        scale["DEFAULT"] = base
        return scale

    # ── Typography ──────────────────────────────────────────

    def _typography(self, style: str) -> Dict:
        families = {
            "modern": {
                "sans": "Inter, system-ui, -apple-system, sans-serif",
                "serif": "Merriweather, Georgia, serif",
                "mono": "JetBrains Mono, Fira Code, monospace",
            },
            "classic": {
                "sans": "Helvetica Neue, Arial, sans-serif",
                "serif": "Georgia, Times New Roman, serif",
                "mono": "Courier New, monospace",
            },
            "playful": {
                "sans": "Poppins, Nunito, sans-serif",
                "serif": "Playfair Display, Georgia, serif",
                "mono": "Source Code Pro, monospace",
            },
            "brutalist": {
                "sans": "Space Grotesk, system-ui, sans-serif",
                "serif": "DM Serif Display, Georgia, serif",
                "mono": "Space Mono, monospace",
            },
        }

        sizes = {}
        labels = ["xs", "sm", "base", "lg", "xl", "2xl", "3xl", "4xl", "5xl", "display"]
        base_idx = labels.index("base")
        for i, label in enumerate(labels):
            factor = self.type_scale_ratio ** (i - base_idx)
            sizes[label] = f"{round(self.base_font_size * factor)}px"

        return {
            "fontFamily": families.get(style, families["modern"]),
            "fontSize": sizes,
            "fontWeight": {
                "thin": 100, "light": 300, "normal": 400,
                "medium": 500, "semibold": 600, "bold": 700, "black": 900,
            },
            "lineHeight": {
                "none": 1, "tight": 1.25, "snug": 1.375,
                "normal": 1.5, "relaxed": 1.625, "loose": 2,
            },
            "letterSpacing": {
                "tighter": "-0.05em", "tight": "-0.025em", "normal": "0",
                "wide": "0.025em", "wider": "0.05em", "widest": "0.1em",
            },
        }

    # ── Spacing ─────────────────────────────────────────────

    def _spacing(self) -> Dict:
        multipliers = {
            "0": 0, "px": 1, "0.5": 2, "1": 4, "1.5": 6, "2": 8,
            "2.5": 10, "3": 12, "4": 16, "5": 20, "6": 24, "7": 28,
            "8": 32, "9": 36, "10": 40, "12": 48, "14": 56, "16": 64,
            "20": 80, "24": 96, "32": 128, "40": 160, "48": 192,
        }
        return {k: f"{v}px" for k, v in multipliers.items()}

    # ── Sizing ──────────────────────────────────────────────

    def _sizing(self) -> Dict:
        return {
            "container": {"sm": "640px", "md": "768px", "lg": "1024px", "xl": "1280px", "2xl": "1536px"},
            "sidebar": {"collapsed": "64px", "default": "256px", "wide": "320px"},
            "header": {"sm": "48px", "default": "64px", "lg": "80px"},
            "touchTarget": {"min": "44px", "comfortable": "48px"},
            "icon": {"xs": "12px", "sm": "16px", "md": "20px", "lg": "24px", "xl": "32px"},
        }

    # ── Borders ─────────────────────────────────────────────

    def _borders(self, style: str) -> Dict:
        radius = {
            "modern": {"none": "0", "sm": "4px", "DEFAULT": "8px", "md": "12px", "lg": "16px", "xl": "24px", "full": "9999px"},
            "classic": {"none": "0", "sm": "2px", "DEFAULT": "4px", "md": "6px", "lg": "8px", "xl": "12px", "full": "9999px"},
            "playful": {"none": "0", "sm": "8px", "DEFAULT": "16px", "md": "20px", "lg": "24px", "xl": "32px", "full": "9999px"},
            "brutalist": {"none": "0", "sm": "0", "DEFAULT": "0", "md": "2px", "lg": "4px", "xl": "8px", "full": "9999px"},
        }
        return {
            "radius": radius.get(style, radius["modern"]),
            "width": {"none": "0", "DEFAULT": "1px", "2": "2px", "4": "4px"},
        }

    # ── Shadows ─────────────────────────────────────────────

    def _shadows(self, style: str) -> Dict:
        if style == "brutalist":
            return {
                "sm": "2px 2px 0 rgba(0,0,0,0.25)",
                "DEFAULT": "4px 4px 0 rgba(0,0,0,0.25)",
                "md": "6px 6px 0 rgba(0,0,0,0.25)",
                "lg": "8px 8px 0 rgba(0,0,0,0.25)",
            }
        return {
            "none": "none",
            "sm": "0 1px 2px 0 rgba(0,0,0,0.05)",
            "DEFAULT": "0 1px 3px 0 rgba(0,0,0,0.1), 0 1px 2px -1px rgba(0,0,0,0.1)",
            "md": "0 4px 6px -1px rgba(0,0,0,0.1), 0 2px 4px -2px rgba(0,0,0,0.1)",
            "lg": "0 10px 15px -3px rgba(0,0,0,0.1), 0 4px 6px -4px rgba(0,0,0,0.1)",
            "xl": "0 20px 25px -5px rgba(0,0,0,0.1), 0 8px 10px -6px rgba(0,0,0,0.1)",
            "2xl": "0 25px 50px -12px rgba(0,0,0,0.25)",
            "inner": "inset 0 2px 4px 0 rgba(0,0,0,0.05)",
        }

    # ── Animation ───────────────────────────────────────────

    def _animation(self) -> Dict:
        return {
            "duration": {"instant": "0ms", "fast": "150ms", "DEFAULT": "250ms", "slow": "350ms", "slower": "500ms"},
            "easing": {
                "DEFAULT": "cubic-bezier(0.4, 0, 0.2, 1)",
                "in": "cubic-bezier(0.4, 0, 1, 1)",
                "out": "cubic-bezier(0, 0, 0.2, 1)",
                "inOut": "cubic-bezier(0.4, 0, 0.2, 1)",
                "spring": "cubic-bezier(0.68, -0.55, 0.265, 1.55)",
            },
        }

    # ── Breakpoints ─────────────────────────────────────────

    def _breakpoints(self) -> Dict:
        return {"xs": "480px", "sm": "640px", "md": "768px", "lg": "1024px", "xl": "1280px", "2xl": "1536px"}

    # ── Z-Index ─────────────────────────────────────────────

    def _z_index(self) -> Dict:
        return {
            "hide": -1, "base": 0, "dropdown": 1000, "sticky": 1020,
            "overlay": 1030, "modal": 1040, "popover": 1050,
            "tooltip": 1060, "notification": 1070, "max": 9999,
        }

    # ── Export ──────────────────────────────────────────────

    def export(self, tokens: Dict, fmt: str = "json") -> str:
        if fmt == "json":
            return json.dumps(tokens, indent=2)
        elif fmt == "css":
            return self._to_css(tokens)
        elif fmt == "scss":
            return self._to_scss(tokens)
        elif fmt == "tailwind":
            return self._to_tailwind(tokens)
        return json.dumps(tokens, indent=2)

    def _to_css(self, tokens: Dict) -> str:
        lines = [":root {"]
        self._flatten(tokens, "", lines, "  --{key}: {val};")
        lines.append("}")
        return "\n".join(lines)

    def _to_scss(self, tokens: Dict) -> str:
        lines = []
        self._flatten(tokens, "", lines, "${key}: {val};")
        return "\n".join(lines)

    def _to_tailwind(self, tokens: Dict) -> str:
        """Gera extend para tailwind.config.ts"""
        config = {
            "colors": tokens.get("colors", {}),
            "spacing": tokens.get("spacing", {}),
            "fontSize": tokens.get("typography", {}).get("fontSize", {}),
            "fontFamily": tokens.get("typography", {}).get("fontFamily", {}),
            "borderRadius": tokens.get("borders", {}).get("radius", {}),
            "boxShadow": tokens.get("shadows", {}),
            "screens": tokens.get("breakpoints", {}),
            "zIndex": tokens.get("zIndex", {}),
        }
        return f"// Tailwind extend config\nexport const designTokens = {json.dumps(config, indent=2)}"

    def _flatten(self, obj, prefix, lines, template):
        for key, val in obj.items():
            if key == "meta":
                continue
            full_key = f"{prefix}-{key}" if prefix else key
            if isinstance(val, dict):
                self._flatten(val, full_key, lines, template)
            else:
                lines.append(template.format(key=full_key, val=val))

    # ── Helpers ─────────────────────────────────────────────

    def _hex_to_rgb(self, h: str) -> Tuple[int, int, int]:
        h = h.lstrip("#")
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))

    def _rgb_to_hex(self, rgb: Tuple[int, int, int]) -> str:
        return "#{:02x}{:02x}{:02x}".format(*rgb)

    def _shift_hue(self, hex_color: str, degrees: int) -> str:
        r, g, b = self._hex_to_rgb(hex_color)
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        h = (h + degrees / 360) % 1
        nr, ng, nb = colorsys.hsv_to_rgb(h, s, v)
        return self._rgb_to_hex((int(nr * 255), int(ng * 255), int(nb * 255)))

    def _lighten(self, hex_color: str, amount: float) -> str:
        r, g, b = self._hex_to_rgb(hex_color)
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        v = min(1, v + amount)
        nr, ng, nb = colorsys.hsv_to_rgb(h, s, v)
        return self._rgb_to_hex((int(nr * 255), int(ng * 255), int(nb * 255)))


def main():
    brand = sys.argv[1] if len(sys.argv) > 1 else "#0066CC"
    style = sys.argv[2] if len(sys.argv) > 2 else "modern"
    fmt = sys.argv[3] if len(sys.argv) > 3 else "json"

    gen = DesignTokenGenerator()
    tokens = gen.generate(brand, style)

    if fmt == "summary":
        print("=" * 50)
        print(f"DESIGN TOKENS | {style} | {brand}")
        print("=" * 50)
        for section, data in tokens.items():
            if section == "meta":
                continue
            count = len(data) if isinstance(data, dict) else 1
            print(f"  {section}: {count} tokens")
        print(f"\nFormatos: json, css, scss, tailwind")
    else:
        print(gen.export(tokens, fmt))


if __name__ == "__main__":
    main()
