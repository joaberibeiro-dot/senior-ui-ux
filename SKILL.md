---
name: senior-ui-ux
description: Skill completa de UI/UX para produto digital. Design system, componentes, acessibilidade, padrões de interação, heurísticas, prototipação e auditoria visual. Stack principal Next.js + Tailwind + shadcn/ui. Use quando criar interfaces, revisar UX, definir design system, auditar acessibilidade ou prototipar telas.
allowed-tools: Bash(npx shadcn:*), Bash(npx create-next-app:*), Bash(npm:*), Bash(python:*), Write, Edit, Read
---

# Senior UI/UX

Skill unificada de UI e UX para produtos digitais. Combina design system, padrões de componentes, acessibilidade, heurísticas de usabilidade e prototipação rapida.

## Quando usar

- Criar ou revisar interfaces de produto
- Definir ou auditar design system
- Prototipar telas rapidamente
- Avaliar acessibilidade (WCAG 2.1)
- Aplicar heuristicas de Nielsen
- Criar componentes reutilizaveis
- Gerar design tokens
- Auditar UI existente

## Stack Principal

- **Framework:** Next.js 14+ (App Router)
- **Styling:** Tailwind CSS 3.4+
- **Componentes:** shadcn/ui (40+ componentes)
- **Icons:** Lucide React
- **Animações:** Framer Motion / Tailwind transitions
- **Fontes:** Inter (UI), Geist (alt), system-ui fallback

## Scripts

### 1. Design Token Generator (herdado de ui-design-system, melhorado)
```bash
python scripts/design_token_generator.py "#0066CC" modern css
# Estilos: modern, classic, playful, brutalist
# Formatos: json, css, scss, tailwind
```

### 2. UI Auditor
```bash
python scripts/ui_auditor.py <caminho-do-projeto>
# Audita: contraste, hierarquia, consistencia, acessibilidade
```

## Principios Fundamentais

### 1. Anti-AI-Slop (do artifacts-builder)
NUNCA fazer:
- Layouts excessivamente centralizados
- Gradientes roxos genéricos
- Border-radius uniformes em tudo
- Fonte Inter em TUDO sem variação
- Cards identicos em grid 3x3
- Hero sections com "Welcome to..."
- Icones decorativos sem funcao

### 2. Hierarquia Visual
- **Uma** ação primaria por tela (CTA)
- Maximo 3 niveis de hierarquia tipografica visiveis
- Contraste minimo 4.5:1 (AA) para texto, 3:1 para texto grande
- Espaço negativo é um elemento de design, não "espaço vazio"

### 3. Layout (8pt Grid)
- Base unit: 8px
- Spacing: 4, 8, 12, 16, 24, 32, 48, 64, 96
- Container max: 1280px (xl) para conteudo, 1536px (2xl) para dashboards
- Sidebar: 240-280px fixa, 64px colapsada
- Margins laterais: 16px (mobile), 24px (tablet), 32px (desktop)

### 4. Responsividade (Mobile-First)
```
xs: 480px   — telefones grandes
sm: 640px   — telefones landscape
md: 768px   — tablets portrait
lg: 1024px  — tablets landscape / laptops
xl: 1280px  — desktops
2xl: 1536px — telas grandes
```

## Padrões de Componentes shadcn/ui

### Estrutura de Diretórios
```
src/
├── components/
│   ├── ui/              # shadcn (nunca editar direto)
│   ├── layout/          # Header, Sidebar, Footer, Shell
│   ├── forms/           # FormField, SearchInput, Filters
│   ├── data-display/    # DataTable, StatCard, Chart
│   ├── feedback/        # Toast, Alert, EmptyState, Loading
│   └── navigation/      # Breadcrumb, TabNav, Pagination
├── lib/
│   └── utils.ts         # cn() e helpers
└── styles/
    └── globals.css      # CSS variables, theme tokens
```

### Composição de Componentes
```tsx
// BOM: composicao com slots
<Card>
  <CardHeader>
    <CardTitle>Titulo</CardTitle>
    <CardDescription>Subtitulo</CardDescription>
  </CardHeader>
  <CardContent>...</CardContent>
  <CardFooter>...</CardFooter>
</Card>

// RUIM: props massivas
<Card title="..." subtitle="..." content="..." footer="..." />
```

### Padrões de Estado
```tsx
// Loading skeleton (não spinner genérico)
<Skeleton className="h-4 w-[250px]" />

// Empty state com ação
<div className="flex flex-col items-center gap-4 py-12">
  <FileX className="h-12 w-12 text-muted-foreground" />
  <p className="text-sm text-muted-foreground">Nenhum resultado</p>
  <Button variant="outline" size="sm">Criar primeiro</Button>
</div>

// Error state com retry
<Alert variant="destructive">
  <AlertDescription>
    Erro ao carregar. <Button variant="link" onClick={retry}>Tentar novamente</Button>
  </AlertDescription>
</Alert>
```

### Formulários
```tsx
// Sempre com labels e mensagens de erro
<div className="space-y-2">
  <Label htmlFor="email">Email</Label>
  <Input id="email" type="email" placeholder="voce@exemplo.com" />
  {error && <p className="text-sm text-destructive">{error}</p>}
</div>

// Botão de submit com loading state
<Button disabled={isLoading}>
  {isLoading && <Loader2 className="mr-2 h-4 w-4 animate-spin" />}
  Salvar
</Button>
```

## Heuristicas de Nielsen (Checklist)

1. **Visibilidade do status** — Loading states, progress bars, toasts de confirmação
2. **Correspondência com mundo real** — Linguagem do usuario, não jargão técnico
3. **Controle e liberdade** — Undo, cancelar, voltar sempre acessíveis
4. **Consistência** — Mesmos padrões visuais e interativos em toda a app
5. **Prevenção de erros** — Confirmação antes de ações destrutivas, validação inline
6. **Reconhecimento > memória** — Labels claras, breadcrumbs, contexto visivel
7. **Flexibilidade** — Atalhos de teclado, bulk actions, filtros avançados
8. **Design minimalista** — Só o necessário na tela, progressive disclosure
9. **Recuperação de erros** — Mensagens claras com ação sugerida
10. **Ajuda** — Tooltips, onboarding, help contextual

## Acessibilidade (WCAG 2.1 AA)

### Obrigatório
- `aria-label` em botões com só ícone
- `role` correto em elementos custom
- Focus ring visível (outline, não só cor)
- Skip-to-content link
- Alt text em imagens informativas (decorativas = `alt=""`)
- Formulários com `htmlFor` + `id` sempre pareados
- Ordem de tab lógica (sem `tabIndex` > 0)

### Contraste
```
Texto normal (< 18px): 4.5:1 mínimo
Texto grande (>= 18px bold ou >= 24px): 3:1 mínimo
Elementos de UI (bordas, ícones): 3:1 mínimo
Foco: 3:1 contra background
```

### Semântica HTML
```html
<!-- BOM -->
<nav aria-label="Principal">...</nav>
<main>...</main>
<aside aria-label="Filtros">...</aside>
<button type="button">Ação</button>

<!-- RUIM -->
<div onclick="...">Ação</div>
<div class="nav">...</div>
```

## Padrões de Interação

### Feedback Visual
| Ação | Feedback | Tempo |
|------|----------|-------|
| Click | Ripple / press state | < 100ms |
| Submit | Loading spinner no botão | imediato |
| Sucesso | Toast verde + ícone check | 3-5s auto-dismiss |
| Erro | Toast vermelho + mensagem ação | persist até dismiss |
| Delete | Confirmação dialog | antes da ação |
| Navegação | Skeleton loading | imediato |

### Animações (Framer Motion / CSS)
```css
/* Transições padrão */
--duration-fast: 150ms;
--duration-default: 250ms;
--duration-slow: 350ms;
--easing-default: cubic-bezier(0.4, 0, 0.2, 1);
--easing-spring: cubic-bezier(0.68, -0.55, 0.265, 1.55);
```

Regras:
- Duração proporcional à distância do movimento
- Elementos entrando: ease-out
- Elementos saindo: ease-in
- Transições de estado: ease-in-out
- Nunca animar mais de 2 propriedades ao mesmo tempo
- Respeitar `prefers-reduced-motion`

### Dark Mode
```css
/* Usar CSS variables com Tailwind */
@layer base {
  :root {
    --background: 0 0% 100%;
    --foreground: 222.2 84% 4.9%;
    /* ... */
  }
  .dark {
    --background: 222.2 84% 4.9%;
    --foreground: 210 40% 98%;
    /* ... */
  }
}
```

Regras:
- Nunca inverter cores diretamente (dark != invert)
- Reduzir saturação em 10-20% no dark mode
- Sombras = borders sutis no dark mode
- Elevar superfícies com lightness, não shadows

## Templates de Página

### Dashboard
```
┌─────────────────────────────────────────┐
│ Header (h-16, border-b)                 │
├──────────┬──────────────────────────────┤
│ Sidebar  │ Main Content                 │
│ (w-64)   │ ┌──────┬──────┬──────┐      │
│          │ │ Stat │ Stat │ Stat │      │
│ nav      │ ├──────┴──────┴──────┤      │
│ items    │ │ Chart / Table       │      │
│          │ │                     │      │
│          │ ├─────────────────────┤      │
│          │ │ Recent Activity     │      │
└──────────┴┴─────────────────────┴──────┘
```

### Settings
```
┌─────────────────────────────────────────┐
│ Header + Breadcrumb                     │
├──────────┬──────────────────────────────┤
│ Sidebar  │ Section Title                │
│ tabs     │ Description text             │
│ (w-48)   │ ┌─────────────────────┐      │
│          │ │ Form fields         │      │
│ General  │ │ ...                 │      │
│ Profile  │ │ ...                 │      │
│ Billing  │ ├─────────────────────┤      │
│ Team     │ │ [Cancel] [Save]     │      │
└──────────┴┴─────────────────────┴──────┘
```

### Lista / CRUD
```
┌─────────────────────────────────────────┐
│ Page Title            [+ Criar Novo]    │
├─────────────────────────────────────────┤
│ [Search...] [Filtros] [Ordenar]         │
├─────────────────────────────────────────┤
│ │ Item 1              │ ações │ ▸      │
│ │ Item 2              │ ações │ ▸      │
│ │ Item 3              │ ações │ ▸      │
├─────────────────────────────────────────┤
│ Mostrando 1-10 de 50  [< 1 2 3 4 5 >] │
└─────────────────────────────────────────┘
```

## Cores — Regras

### Paleta Semântica (sempre presente)
```
Primary:     Ação principal, links, CTA
Secondary:   Ações secundárias, tags
Destructive: Delete, erro, alerta crítico
Muted:       Texto secundário, backgrounds sutis
Accent:      Hover states, highlights
```

### Uso de cor
- Máximo 1 cor de destaque por seção
- Cinza para 80% da interface, cor para 20%
- Status: verde=sucesso, amarelo=aviso, vermelho=erro, azul=info
- Nunca depender só de cor para comunicar informação (sempre + ícone ou texto)

## Tipografia — Escala Modular (1.25 ratio)

```
caption:  12px / 1.5 / normal
small:    14px / 1.5 / normal
body:     16px / 1.5 / normal
lg:       20px / 1.5 / medium
h6:       16px / 1.5 / semibold
h5:       20px / 1.5 / semibold
h4:       24px / 1.4 / semibold
h3:       28px / 1.4 / semibold
h2:       36px / 1.3 / bold
h1:       48px / 1.2 / bold
display:  60px / 1.1 / bold
```

## Checklist de Qualidade UI

Antes de considerar uma tela "pronta":

- [ ] Hierarquia visual clara (olho sabe pra onde ir)
- [ ] Apenas 1 CTA primário por viewport
- [ ] Loading, empty e error states implementados
- [ ] Funciona em mobile (320px mínimo)
- [ ] Contraste AA em todos os textos
- [ ] Focus states visiveis (tab navigation)
- [ ] Sem texto órfão (linhas solitarias no final)
- [ ] Espaçamento consistente (grid 8px)
- [ ] Dark mode funcional (se aplicável)
- [ ] Animações respeitam prefers-reduced-motion

## Referências

- `references/ui_patterns.md` — Padrões de UI com exemplos de código
- `references/accessibility_checklist.md` — Checklist WCAG 2.1 AA completo
- `references/component_recipes.md` — Receitas de componentes prontos (shadcn + Tailwind)
- `scripts/design_token_generator.py` — Gerador de design tokens
- `scripts/ui_auditor.py` — Auditor de UI automatizado
