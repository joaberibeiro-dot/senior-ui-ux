# Checklist de Acessibilidade — WCAG 2.1 AA

## Perceivable (Perceptível)

### 1.1 Alternativas em Texto
- [ ] Imagens informativas têm `alt` descritivo
- [ ] Imagens decorativas têm `alt=""`
- [ ] Ícones SVG têm `aria-hidden="true"` quando decorativos
- [ ] Ícones SVG têm `role="img"` + `aria-label` quando informativos
- [ ] CAPTCHAs têm alternativa acessível

### 1.2 Mídia
- [ ] Vídeos têm legendas
- [ ] Áudio tem transcrição

### 1.3 Adaptável
- [ ] Estrutura semântica: h1 → h2 → h3 (sem pular níveis)
- [ ] Listas usam `<ul>`, `<ol>`, `<dl>`
- [ ] Tabelas têm `<thead>`, `<th scope="col">`, `<caption>`
- [ ] Formulários usam `<fieldset>` + `<legend>` para grupos
- [ ] Não depende de layout visual para transmitir significado

### 1.4 Distinguível
- [ ] Contraste texto normal: >= 4.5:1
- [ ] Contraste texto grande (18px bold / 24px): >= 3:1
- [ ] Contraste elementos UI: >= 3:1
- [ ] Texto redimensionável até 200% sem perda
- [ ] Não usa apenas cor para transmitir informação
- [ ] Espaçamento de texto ajustável sem quebrar layout

## Operable (Operável)

### 2.1 Teclado
- [ ] Todas as funcionalidades acessíveis por teclado
- [ ] Focus visível em todos os elementos interativos
- [ ] Sem keyboard traps (Tab + Shift+Tab funcionam)
- [ ] Skip-to-content link presente
- [ ] Atalhos de teclado documentados
- [ ] Ordem de tab lógica e previsível

### 2.2 Tempo
- [ ] Timeouts podem ser estendidos
- [ ] Conteúdo em movimento pode ser pausado
- [ ] Auto-dismiss de toasts >= 5 segundos

### 2.3 Convulsões
- [ ] Sem flashes > 3 por segundo

### 2.4 Navegável
- [ ] Título de página descritivo (`<title>`)
- [ ] Links têm texto descritivo (não "clique aqui")
- [ ] Breadcrumbs presentes em hierarquias profundas
- [ ] Focus order match visual order
- [ ] Múltiplas formas de encontrar conteúdo (nav + search)

### 2.5 Modalidades de Input
- [ ] Touch targets >= 44x44px
- [ ] Gestos complexos têm alternativa simples
- [ ] Drag-and-drop tem alternativa de botão

## Understandable (Compreensível)

### 3.1 Legível
- [ ] `lang` definido no `<html>`
- [ ] Linguagem clara, sem jargão desnecessário

### 3.2 Previsível
- [ ] Navegação consistente entre páginas
- [ ] Componentes similares se comportam de forma similar
- [ ] Mudanças de contexto só por ação do usuário

### 3.3 Assistência de Input
- [ ] Erros identificados claramente (cor + texto + ícone)
- [ ] Labels descritivas nos campos
- [ ] Sugestões de correção para erros
- [ ] Confirmação antes de ações irreversíveis
- [ ] `aria-invalid` em campos com erro
- [ ] `aria-describedby` vinculando campo à mensagem de erro

## Robust (Robusto)

### 4.1 Compatível
- [ ] HTML válido (sem IDs duplicados)
- [ ] ARIA roles, states e properties corretos
- [ ] Nome e role identificáveis para todos os componentes UI
- [ ] Status messages usam `aria-live` ou `role="status"`

## ARIA — Referência Rápida

### Roles comuns
```html
<nav role="navigation">        <!-- navegação -->
<main role="main">              <!-- conteúdo principal -->
<aside role="complementary">    <!-- sidebar -->
<div role="alert">              <!-- alerta urgente -->
<div role="status">             <!-- atualização não urgente -->
<div role="dialog">             <!-- modal -->
<div role="tablist">            <!-- abas -->
```

### States comuns
```html
aria-expanded="true|false"      <!-- acordeão, dropdown -->
aria-selected="true|false"      <!-- tab, item de lista -->
aria-hidden="true|false"        <!-- visibilidade para AT -->
aria-disabled="true|false"      <!-- desabilitado para AT -->
aria-invalid="true|false"       <!-- campo com erro -->
aria-busy="true|false"          <!-- carregando -->
aria-current="page|step|true"   <!-- item atual -->
```

### Properties comuns
```html
aria-label="Texto descritivo"         <!-- label invisível -->
aria-labelledby="id-do-titulo"        <!-- label visível -->
aria-describedby="id-da-descricao"    <!-- descrição adicional -->
aria-live="polite|assertive"          <!-- atualizações dinâmicas -->
aria-controls="id-do-painel"          <!-- controla outro elemento -->
aria-haspopup="true|menu|dialog"      <!-- tem popup -->
```

## Ferramentas de Teste

### Automatizado
- axe DevTools (extensão Chrome)
- Lighthouse (aba Accessibility)
- eslint-plugin-jsx-a11y

### Manual
- Tab navigation (tudo acessível?)
- Screen reader (VoiceOver / NVDA)
- Zoom 200% (layout quebra?)
- Modo alto contraste do OS
- prefers-reduced-motion (animações param?)

### Contraste
- WebAIM Contrast Checker
- Colour Contrast Analyser (desktop)
- Chrome DevTools > Rendering > Emulate vision deficiencies
