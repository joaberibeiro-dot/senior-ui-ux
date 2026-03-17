#!/usr/bin/env python3
"""
UI Auditor — Senior UI/UX Skill
Audita projetos Next.js/React para problemas comuns de UI/UX.

Uso:
  python ui_auditor.py /path/to/project
  python ui_auditor.py /path/to/project --fix  (sugere correções)
"""

import os
import re
import sys
from pathlib import Path
from typing import Dict, List, Tuple

# Severidade
CRITICAL = "CRITICAL"
WARNING = "WARNING"
INFO = "INFO"


class UIAuditor:
    def __init__(self, project_path: str):
        self.root = Path(project_path)
        self.issues: List[Dict] = []
        self.stats = {"files_scanned": 0, "critical": 0, "warning": 0, "info": 0}

    def audit(self) -> List[Dict]:
        """Executa todas as verificações"""
        tsx_files = list(self.root.rglob("*.tsx")) + list(self.root.rglob("*.jsx"))
        css_files = list(self.root.rglob("*.css"))

        # Filtrar node_modules e .next
        tsx_files = [f for f in tsx_files if "node_modules" not in str(f) and ".next" not in str(f)]
        css_files = [f for f in css_files if "node_modules" not in str(f) and ".next" not in str(f)]

        for f in tsx_files:
            self.stats["files_scanned"] += 1
            content = f.read_text(errors="ignore")
            self._check_accessibility(f, content)
            self._check_anti_patterns(f, content)
            self._check_responsiveness(f, content)
            self._check_loading_states(f, content)
            self._check_semantic_html(f, content)

        for f in css_files:
            self.stats["files_scanned"] += 1
            content = f.read_text(errors="ignore")
            self._check_css_issues(f, content)

        # Contabilizar
        for issue in self.issues:
            self.stats[issue["severity"].lower()] += 1

        return self.issues

    # ── Accessibility ───────────────────────────────────────

    def _check_accessibility(self, filepath: Path, content: str):
        rel = filepath.relative_to(self.root)

        # Botão com só ícone sem aria-label
        icon_buttons = re.findall(r'<Button[^>]*size="icon"[^>]*>', content)
        for btn in icon_buttons:
            if "aria-label" not in btn:
                self._add(CRITICAL, str(rel), "Botão de ícone sem aria-label", btn.strip()[:80])

        # img sem alt
        imgs = re.findall(r"<img[^>]*>", content)
        for img in imgs:
            if 'alt=' not in img:
                self._add(CRITICAL, str(rel), "Imagem sem atributo alt", img.strip()[:80])

        # Input sem id+label pareados
        inputs = re.findall(r'<Input[^>]*>', content)
        for inp in inputs:
            if 'id=' not in inp:
                self._add(WARNING, str(rel), "Input sem id (dificulta pareamento com Label)", inp.strip()[:80])

        # onClick em div
        div_clicks = re.findall(r'<div[^>]*onClick[^>]*>', content)
        for div in div_clicks:
            self._add(WARNING, str(rel), "onClick em <div> — usar <button> para acessibilidade", div.strip()[:80])

        # Heading sem hierarquia
        headings = re.findall(r'<h(\d)', content)
        if headings:
            levels = [int(h) for h in headings]
            for i in range(1, len(levels)):
                if levels[i] > levels[i-1] + 1:
                    self._add(WARNING, str(rel), f"Pulo de heading: h{levels[i-1]} -> h{levels[i]}", "Headings devem ser sequenciais")

    # ── Anti-Patterns ───────────────────────────────────────

    def _check_anti_patterns(self, filepath: Path, content: str):
        rel = filepath.relative_to(self.root)

        # Gradiente roxo genérico (AI slop)
        if re.search(r'(from-purple|to-purple|bg-gradient.*purple|violet.*gradient)', content, re.I):
            self._add(INFO, str(rel), "Gradiente roxo detectado (possível AI slop)", "Considere paleta mais única")

        # text-center em excesso
        center_count = content.count("text-center")
        if center_count > 5:
            self._add(WARNING, str(rel), f"text-center usado {center_count}x — conteúdo geralmente é left-aligned", "")

        # !important em className
        if "!important" in content or "!" in re.findall(r'className="[^"]*"', content).__repr__():
            important_matches = re.findall(r'![a-z]', content)
            # Tailwind ! prefix is ok, CSS !important is not
            pass

        # Botão sem type
        raw_buttons = re.findall(r'<button(?!\s[^>]*type=)[^>]*>', content)
        for btn in raw_buttons:
            self._add(WARNING, str(rel), "Botão HTML sem type= (pode submeter forms acidentalmente)", btn.strip()[:80])

        # Hardcoded colors
        hardcoded = re.findall(r'(?:color|background):\s*#[0-9a-fA-F]{3,8}', content)
        if hardcoded:
            self._add(INFO, str(rel), f"{len(hardcoded)} cores hardcoded — usar CSS variables/Tailwind theme", hardcoded[0])

    # ── Responsiveness ──────────────────────────────────────

    def _check_responsiveness(self, filepath: Path, content: str):
        rel = filepath.relative_to(self.root)

        # Fixed widths sem responsivo
        fixed_widths = re.findall(r'w-\[(\d+)px\]', content)
        for w in fixed_widths:
            if int(w) > 400:
                self._add(WARNING, str(rel), f"Largura fixa w-[{w}px] pode quebrar em mobile", "Considere max-w ou responsivo")

        # Grid sem breakpoints
        grids = re.findall(r'grid-cols-(\d+)', content)
        for g in grids:
            if int(g) > 2:
                # Verificar se tem breakpoint prefix
                line_match = re.search(rf'(?:sm:|md:|lg:)?grid-cols-{g}', content)
                if line_match and not re.search(rf'(sm|md|lg|xl):grid-cols-{g}', content):
                    self._add(WARNING, str(rel), f"grid-cols-{g} sem breakpoint — vai ser {g} colunas em mobile", "Adicione sm: ou md: prefix")

    # ── Loading States ──────────────────────────────────────

    def _check_loading_states(self, filepath: Path, content: str):
        rel = filepath.relative_to(self.root)

        # Fetch sem loading state
        has_fetch = bool(re.search(r'(fetch|axios|supabase|useSWR|useQuery)', content))
        has_loading = bool(re.search(r'(loading|isLoading|isPending|Skeleton|skeleton)', content))

        if has_fetch and not has_loading:
            self._add(WARNING, str(rel), "Chamada async detectada sem loading state visível", "Adicione Skeleton ou estado de loading")

    # ── Semantic HTML ───────────────────────────────────────

    def _check_semantic_html(self, filepath: Path, content: str):
        rel = filepath.relative_to(self.root)

        # Página sem main/nav/header
        if "page.tsx" in str(filepath) or "layout.tsx" in str(filepath):
            if "<main" not in content and "page.tsx" in str(filepath):
                self._add(INFO, str(rel), "Página sem <main> — melhora SEO e acessibilidade", "")
            if "layout.tsx" in str(filepath) and "<nav" not in content and "Sidebar" not in content:
                self._add(INFO, str(rel), "Layout sem <nav> — considere navegação semântica", "")

    # ── CSS Issues ──────────────────────────────────────────

    def _check_css_issues(self, filepath: Path, content: str):
        rel = filepath.relative_to(self.root)

        # !important
        important_count = content.count("!important")
        if important_count > 3:
            self._add(WARNING, str(rel), f"!important usado {important_count}x — indica problemas de especificidade", "")

        # Z-index altos sem padrão
        z_values = re.findall(r'z-index:\s*(\d+)', content)
        for z in z_values:
            if int(z) > 100 and int(z) not in [1000, 1020, 1030, 1040, 1050, 1060, 1070, 9999]:
                self._add(INFO, str(rel), f"z-index: {z} fora do padrão — use escala semântica", "dropdown:1000, modal:1040, tooltip:1060")

    # ── Helpers ─────────────────────────────────────────────

    def _add(self, severity: str, file: str, message: str, context: str = ""):
        self.issues.append({
            "severity": severity,
            "file": file,
            "message": message,
            "context": context,
        })

    def report(self) -> str:
        lines = []
        lines.append("=" * 60)
        lines.append("UI AUDIT REPORT")
        lines.append("=" * 60)
        lines.append(f"Arquivos analisados: {self.stats['files_scanned']}")
        lines.append(f"Problemas: {self.stats['critical']} critical, {self.stats['warning']} warning, {self.stats['info']} info")
        lines.append("")

        # Agrupar por severidade
        for sev in [CRITICAL, WARNING, INFO]:
            issues = [i for i in self.issues if i["severity"] == sev]
            if not issues:
                continue
            lines.append(f"--- {sev} ({len(issues)}) ---")
            for i in issues:
                lines.append(f"  [{i['file']}] {i['message']}")
                if i["context"]:
                    lines.append(f"    > {i['context']}")
            lines.append("")

        if not self.issues:
            lines.append("Nenhum problema encontrado!")

        # Score
        total = len(self.issues)
        score = max(0, 100 - (self.stats["critical"] * 15 + self.stats["warning"] * 5 + self.stats["info"] * 1))
        lines.append(f"UI Score: {score}/100")

        return "\n".join(lines)


def main():
    if len(sys.argv) < 2:
        print("Uso: python ui_auditor.py <caminho-do-projeto>")
        sys.exit(1)

    project_path = sys.argv[1]
    if not os.path.isdir(project_path):
        print(f"Erro: {project_path} não é um diretório")
        sys.exit(1)

    auditor = UIAuditor(project_path)
    auditor.audit()
    print(auditor.report())


if __name__ == "__main__":
    main()
