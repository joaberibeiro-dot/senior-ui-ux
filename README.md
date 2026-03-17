# Senior UI/UX — Claude Code Skill

Skill completa de UI/UX para produtos digitais. Combina design system, padrões de componentes, acessibilidade, heurísticas de usabilidade e prototipação rápida.

## Stack

- **Framework:** Next.js 14+ (App Router)
- **Styling:** Tailwind CSS 3.4+
- **Componentes:** shadcn/ui (40+ componentes)
- **Icons:** Lucide React
- **Animações:** Framer Motion / CSS transitions

## O que inclui

### SKILL.md (Guia Principal)
- Princípios anti-AI-slop (nada de gradientes roxos genéricos)
- Hierarquia visual e 8pt grid system
- Padrões de componentes shadcn/ui com composição
- 10 Heurísticas de Nielsen como checklist
- Acessibilidade WCAG 2.1 AA
- Padrões de interação e feedback
- Templates de página (Dashboard, Settings, CRUD)
- Regras de cores, tipografia e dark mode
- Checklist de qualidade UI

### References
- **ui_patterns.md** — 7 categorias de componentes com código pronto (Sidebar, DataTable, StatCard, EmptyState, Toast, Forms, Layouts)
- **accessibility_checklist.md** — WCAG 2.1 AA completo + referência ARIA + ferramentas de teste
- **component_recipes.md** — 6 receitas avançadas (Command Palette, Step Wizard, Notification Bell, File Upload, Theme Toggle, Responsive Header)

### Scripts
- **design_token_generator.py** — Gera design tokens completos a partir de uma cor brand
  - 4 estilos: `modern`, `classic`, `playful`, `brutalist`
  - 4 formatos de export: `json`, `css`, `scss`, `tailwind`
- **ui_auditor.py** — Audita projetos React/Next.js para problemas de UI/UX
  - Acessibilidade (aria-label, alt, semântica HTML)
  - Anti-patterns (AI slop, cores hardcoded, onClick em divs)
  - Responsividade (larguras fixas, grids sem breakpoints)
  - Loading states (fetch sem skeleton/loading)
  - Score de 0-100

## Instalação

### Via Claude Code CLI
```bash
# Clonar e instalar como skill
git clone https://github.com/Ebaoj/senior-ui-ux.git ~/.claude/skills/senior-ui-ux
```

### Uso dos Scripts
```bash
# Gerar design tokens
python ~/.claude/skills/senior-ui-ux/scripts/design_token_generator.py "#0066CC" modern css

# Auditar projeto
python ~/.claude/skills/senior-ui-ux/scripts/ui_auditor.py /path/to/project
```

## Fontes

Combinação do melhor de 8 skills existentes:

| Fonte | Contribuição |
|---|---|
| ui-design-system | Design tokens, color scales, 8pt grid |
| ux-researcher-designer | Heurísticas de Nielsen, checklist de qualidade |
| artifacts-builder | Regras anti-AI-slop, shadcn/ui patterns |
| canvas-design | Hierarquia visual, craftsmanship |
| theme-factory | Sistema de estilos multi-tema |
| brand-guidelines | Cores semânticas, font pairing |
| senior-frontend | React patterns, componentes, performance |
| nextjs-project | Estrutura App Router, setup Tailwind |

## Licença

MIT
