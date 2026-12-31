import type { Options, Status } from '../types'
import { DIALECT_OF, languageOf, WORDS, type Words } from './texts.ts'

/** The recommended values. */
export const DEFAULTS: Options = {
  show: true, compact: false, closed: true, playtime: true, achievements: true, free: true, eta: true, interval: 15, language: 'auto',
}
const SWITCHES = ['closed', 'playtime', 'achievements', 'free', 'eta'] as const

export type Line = { color: 'success' | 'warning' | 'inactive'; title: string; parts: string[] }

export function wordsFor(status: Status | null, options: Options, remembered?: string): [Words, string] {
  const wish = options.language !== 'auto' ? options.language : (status?.language ?? remembered)
  const system = languageOf(status?.locale)
  const lang = wish ? languageOf(wish) : DIALECT_OF[system] ?? system // nobody gets a dialect without asking
  return [WORDS[lang]!, lang]
}

/** What the line says, or null for no line. */
export function lineFor(status: Status | null, options: Options, remembered?: string): Line | null {
  if (!options.show || status === null || status.state === 'cloud') return null
  const [w, lang] = wordsFor(status, options, remembered)
  if (status.state !== 'running') {
    if (!options.closed) return null
    return { color: status.state === 'off' ? 'inactive' : 'warning', title: w[status.state], parts: [] }
  }
  const num = (n: number | undefined) => new Intl.NumberFormat(DIALECT_OF[lang] ?? lang).format(n ?? 0)
  const fill = (text: string, n: number | undefined) => text.replace('{n}', num(n))
  const { playtime: p, achievements: a, free: f } = status
  const parts: string[] = []
  if (options.playtime && p) {
    let text = `🎮 ${options.compact ? '' : w.playtime + ' '}${Math.floor((p.progress ?? 0) * 100)} %`
    if (!options.compact) text += ` (${num(p.done)}/${num(p.total)})`
    if (p.running) text += ` · ${fill(w.now, p.active)}`
    if (options.eta && p.running && p.eta && /\d/.test(p.eta)) text += ` · ⏳ ${p.eta}`
    parts.push(text)
  }
  if (options.achievements && a) {
    let text = `🏆 ${options.compact ? '' : w.achievements + ' '}${num(a.unlocked)}/${num(a.total)}`
    if (a.running) text += ` · ${fill(w.now, a.active)}`
    parts.push(text)
  }
  if (options.free && f && (f.running || f.claimed_session)) {
    parts.push(`🎁 ${options.compact ? '' : w.free + ' '}${fill(w.claimed, f.claimed_session)}`)
  }
  if (!options.compact && p && a && f && !p.running && !a.running && !f.running) parts.push(w.idle)
  return { color: 'success', title: w.running, parts }
}

/** `/sia-bar <args>`: the new options, or null when the words are not understood (then: help). */
export function change(options: Options, args: string): Options | null {
  const [name = '', value = ''] = args.trim().split(/\s+/)
  const word = name.toLowerCase()
  if (word === 'on' || word === 'off') return { ...options, show: word === 'on' }
  if (word === 'compact' || word === 'full') return { ...options, compact: word === 'compact' }
  if (word === 'reset') return { ...DEFAULTS }
  if (word === 'interval' && /^\d{1,4}$/.test(value)) return { ...options, interval: Math.min(3600, Math.max(5, Number(value))) }
  if (word === 'language') {
    const lang = Object.keys(WORDS).find(l => l.toLowerCase() === value.toLowerCase())
    return value === 'auto' || lang ? { ...options, language: lang ?? 'auto' } : null
  }
  const key = SWITCHES.find(k => k === word)
  return key && (value === 'on' || value === 'off') ? { ...options, [key]: value === 'on' } : null
}

export function helpFor(options: Options, w: Words): string {
  const onOff = (b: boolean) => (b ? 'on' : 'off')
  return [
    w.help,
    `• on | off  (${onOff(options.show)})`,
    `• compact | full  (${options.compact ? 'compact' : 'full'})`,
    ...SWITCHES.map(k => `• ${k} on | off  (${onOff(options[k])})`),
    `• interval 5–3600  (${options.interval})`,
    `• language auto | ${Object.keys(WORDS).join(' | ')}  (${options.language})`,
    `• ${w.reset}`,
  ].join('\n')
}

/** Options from an older or a damaged store: every value that does not fit is the recommended one. */
export function readOptions(stored: unknown): Options {
  const s = (stored && typeof stored === 'object' ? stored : {}) as Record<string, unknown>
  return Object.fromEntries(
    Object.entries(DEFAULTS).map(([k, d]) => [k, typeof s[k] === typeof d ? s[k] : d]),
  ) as Options
}
