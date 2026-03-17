# Component Recipes — Prontos para Copiar

Receitas de componentes compostos usando shadcn/ui + Tailwind.

## 1. Command Palette (Cmd+K)

```tsx
'use client'
import { useEffect, useState } from 'react'
import {
  CommandDialog, CommandEmpty, CommandGroup, CommandInput,
  CommandItem, CommandList, CommandSeparator,
} from '@/components/ui/command'
import { Home, Settings, Users, Search, FileText } from 'lucide-react'

const commands = [
  { group: 'Navegação', items: [
    { icon: Home, label: 'Dashboard', shortcut: 'G D', action: () => {} },
    { icon: Users, label: 'Usuários', shortcut: 'G U', action: () => {} },
    { icon: Settings, label: 'Configurações', shortcut: 'G S', action: () => {} },
  ]},
  { group: 'Ações', items: [
    { icon: FileText, label: 'Criar novo...', shortcut: 'N', action: () => {} },
    { icon: Search, label: 'Buscar...', shortcut: '/', action: () => {} },
  ]},
]

export function CommandPalette() {
  const [open, setOpen] = useState(false)

  useEffect(() => {
    function onKeyDown(e: KeyboardEvent) {
      if (e.key === 'k' && (e.metaKey || e.ctrlKey)) {
        e.preventDefault()
        setOpen((o) => !o)
      }
    }
    document.addEventListener('keydown', onKeyDown)
    return () => document.removeEventListener('keydown', onKeyDown)
  }, [])

  return (
    <CommandDialog open={open} onOpenChange={setOpen}>
      <CommandInput placeholder="Buscar comando..." />
      <CommandList>
        <CommandEmpty>Nenhum comando encontrado.</CommandEmpty>
        {commands.map((group, gi) => (
          <div key={gi}>
            {gi > 0 && <CommandSeparator />}
            <CommandGroup heading={group.group}>
              {group.items.map((item, ii) => (
                <CommandItem key={ii} onSelect={() => { item.action(); setOpen(false) }}>
                  <item.icon className="mr-2 h-4 w-4" />
                  <span>{item.label}</span>
                  {item.shortcut && (
                    <span className="ml-auto text-xs text-muted-foreground">{item.shortcut}</span>
                  )}
                </CommandItem>
              ))}
            </CommandGroup>
          </div>
        ))}
      </CommandList>
    </CommandDialog>
  )
}
```

## 2. Multi-Step Form (Wizard)

```tsx
'use client'
import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Card, CardContent, CardFooter, CardHeader, CardTitle } from '@/components/ui/card'
import { cn } from '@/lib/utils'
import { Check } from 'lucide-react'

interface Step {
  title: string
  content: React.ReactNode
  validate?: () => boolean
}

export function StepWizard({ steps, onComplete }: { steps: Step[]; onComplete: () => void }) {
  const [current, setCurrent] = useState(0)

  function next() {
    const step = steps[current]
    if (step.validate && !step.validate()) return
    if (current < steps.length - 1) setCurrent(current + 1)
    else onComplete()
  }

  return (
    <Card className="max-w-2xl mx-auto">
      {/* Step indicator */}
      <CardHeader>
        <div className="flex items-center gap-2" role="progressbar" aria-valuenow={current + 1} aria-valuemax={steps.length}>
          {steps.map((step, i) => (
            <div key={i} className="flex items-center gap-2">
              <div className={cn(
                'flex h-8 w-8 items-center justify-center rounded-full text-sm font-medium',
                i < current ? 'bg-primary text-primary-foreground' :
                i === current ? 'border-2 border-primary text-primary' :
                'border-2 border-muted text-muted-foreground'
              )}>
                {i < current ? <Check className="h-4 w-4" /> : i + 1}
              </div>
              <span className={cn('text-sm hidden sm:inline', i === current ? 'font-medium' : 'text-muted-foreground')}>
                {step.title}
              </span>
              {i < steps.length - 1 && <div className="h-px w-8 bg-muted" />}
            </div>
          ))}
        </div>
      </CardHeader>

      <CardContent>
        <CardTitle className="mb-4 sm:hidden">{steps[current].title}</CardTitle>
        {steps[current].content}
      </CardContent>

      <CardFooter className="flex justify-between">
        <Button variant="outline" onClick={() => setCurrent(Math.max(0, current - 1))} disabled={current === 0}>
          Voltar
        </Button>
        <Button onClick={next}>
          {current === steps.length - 1 ? 'Concluir' : 'Próximo'}
        </Button>
      </CardFooter>
    </Card>
  )
}
```

## 3. Notification Bell

```tsx
'use client'
import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Popover, PopoverContent, PopoverTrigger } from '@/components/ui/popover'
import { ScrollArea } from '@/components/ui/scroll-area'
import { Bell } from 'lucide-react'
import { cn } from '@/lib/utils'

interface Notification {
  id: string
  title: string
  description: string
  read: boolean
  time: string
}

export function NotificationBell({ notifications }: { notifications: Notification[] }) {
  const [items, setItems] = useState(notifications)
  const unreadCount = items.filter((n) => !n.read).length

  function markAsRead(id: string) {
    setItems((prev) => prev.map((n) => n.id === id ? { ...n, read: true } : n))
  }

  return (
    <Popover>
      <PopoverTrigger asChild>
        <Button variant="ghost" size="icon" className="relative" aria-label={`${unreadCount} notificações`}>
          <Bell className="h-4 w-4" />
          {unreadCount > 0 && (
            <span className="absolute -right-1 -top-1 flex h-4 w-4 items-center justify-center rounded-full bg-destructive text-[10px] font-bold text-destructive-foreground">
              {unreadCount}
            </span>
          )}
        </Button>
      </PopoverTrigger>
      <PopoverContent className="w-80 p-0" align="end">
        <div className="border-b px-4 py-3">
          <h4 className="text-sm font-semibold">Notificações</h4>
        </div>
        <ScrollArea className="h-80">
          {items.length === 0 ? (
            <p className="p-4 text-sm text-muted-foreground text-center">Sem notificações</p>
          ) : (
            items.map((n) => (
              <button
                key={n.id}
                onClick={() => markAsRead(n.id)}
                className={cn(
                  'flex w-full flex-col gap-1 border-b px-4 py-3 text-left hover:bg-accent transition-colors',
                  !n.read && 'bg-accent/50'
                )}
              >
                <div className="flex items-center justify-between">
                  <span className="text-sm font-medium">{n.title}</span>
                  {!n.read && <span className="h-2 w-2 rounded-full bg-primary" />}
                </div>
                <span className="text-xs text-muted-foreground">{n.description}</span>
                <span className="text-xs text-muted-foreground">{n.time}</span>
              </button>
            ))
          )}
        </ScrollArea>
      </PopoverContent>
    </Popover>
  )
}
```

## 4. File Upload com Preview

```tsx
'use client'
import { useState, useCallback } from 'react'
import { Button } from '@/components/ui/button'
import { Upload, X, FileText } from 'lucide-react'
import { cn } from '@/lib/utils'

export function FileUpload({ accept, maxSize = 5, onUpload }: {
  accept?: string
  maxSize?: number // MB
  onUpload: (files: File[]) => void
}) {
  const [files, setFiles] = useState<File[]>([])
  const [dragOver, setDragOver] = useState(false)

  const handleFiles = useCallback((newFiles: FileList | null) => {
    if (!newFiles) return
    const valid = Array.from(newFiles).filter((f) => f.size <= maxSize * 1024 * 1024)
    setFiles((prev) => [...prev, ...valid])
    onUpload(valid)
  }, [maxSize, onUpload])

  function removeFile(index: number) {
    setFiles((prev) => prev.filter((_, i) => i !== index))
  }

  return (
    <div className="space-y-3">
      <label
        className={cn(
          'flex flex-col items-center gap-2 rounded-lg border-2 border-dashed p-8 cursor-pointer transition-colors',
          dragOver ? 'border-primary bg-primary/5' : 'border-muted hover:border-muted-foreground/50'
        )}
        onDragOver={(e) => { e.preventDefault(); setDragOver(true) }}
        onDragLeave={() => setDragOver(false)}
        onDrop={(e) => { e.preventDefault(); setDragOver(false); handleFiles(e.dataTransfer.files) }}
      >
        <Upload className="h-8 w-8 text-muted-foreground" />
        <p className="text-sm text-muted-foreground">
          Arraste arquivos ou <span className="font-medium text-primary">clique para selecionar</span>
        </p>
        <p className="text-xs text-muted-foreground">Máximo {maxSize}MB</p>
        <input type="file" className="hidden" accept={accept} multiple onChange={(e) => handleFiles(e.target.files)} />
      </label>

      {files.length > 0 && (
        <ul className="space-y-2">
          {files.map((file, i) => (
            <li key={i} className="flex items-center gap-3 rounded-md border px-3 py-2">
              <FileText className="h-4 w-4 text-muted-foreground shrink-0" />
              <span className="flex-1 truncate text-sm">{file.name}</span>
              <span className="text-xs text-muted-foreground">{(file.size / 1024 / 1024).toFixed(1)}MB</span>
              <Button variant="ghost" size="icon" className="h-6 w-6" onClick={() => removeFile(i)} aria-label={`Remover ${file.name}`}>
                <X className="h-3 w-3" />
              </Button>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}
```

## 5. Theme Toggle (Dark/Light)

```tsx
'use client'
import { useTheme } from 'next-themes'
import { Button } from '@/components/ui/button'
import { Moon, Sun } from 'lucide-react'

export function ThemeToggle() {
  const { theme, setTheme } = useTheme()

  return (
    <Button
      variant="ghost"
      size="icon"
      onClick={() => setTheme(theme === 'dark' ? 'light' : 'dark')}
      aria-label={`Mudar para modo ${theme === 'dark' ? 'claro' : 'escuro'}`}
    >
      <Sun className="h-4 w-4 rotate-0 scale-100 transition-all dark:-rotate-90 dark:scale-0" />
      <Moon className="absolute h-4 w-4 rotate-90 scale-0 transition-all dark:rotate-0 dark:scale-100" />
    </Button>
  )
}
```

## 6. Responsive Header

```tsx
'use client'
import { useState } from 'react'
import { Button } from '@/components/ui/button'
import { Sheet, SheetContent, SheetTrigger } from '@/components/ui/sheet'
import { Menu } from 'lucide-react'

const links = [
  { label: 'Dashboard', href: '/' },
  { label: 'Projetos', href: '/projects' },
  { label: 'Equipe', href: '/team' },
]

export function Header() {
  return (
    <header className="sticky top-0 z-50 w-full border-b bg-background/95 backdrop-blur supports-[backdrop-filter]:bg-background/60">
      <div className="container flex h-16 items-center justify-between">
        <a href="/" className="font-bold text-lg">Logo</a>

        {/* Desktop nav */}
        <nav className="hidden md:flex items-center gap-6" aria-label="Principal">
          {links.map((link) => (
            <a key={link.href} href={link.href} className="text-sm text-muted-foreground hover:text-foreground transition-colors">
              {link.label}
            </a>
          ))}
        </nav>

        {/* Mobile nav */}
        <Sheet>
          <SheetTrigger asChild className="md:hidden">
            <Button variant="ghost" size="icon" aria-label="Abrir menu">
              <Menu className="h-5 w-5" />
            </Button>
          </SheetTrigger>
          <SheetContent side="right" className="w-64">
            <nav className="flex flex-col gap-4 mt-8" aria-label="Principal">
              {links.map((link) => (
                <a key={link.href} href={link.href} className="text-lg font-medium hover:text-primary transition-colors">
                  {link.label}
                </a>
              ))}
            </nav>
          </SheetContent>
        </Sheet>
      </div>
    </header>
  )
}
```
