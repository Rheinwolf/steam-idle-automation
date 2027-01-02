import { expect, mock, test } from 'claude-code/testing'

import type { Status } from '../types'
import { DIALECT_OF, languageOf, WORDS } from '../hooks/texts.ts'
import { change, DEFAULTS, lineFor, readOptions, wordsFor } from '../hooks/view.ts'

const RUNNING: Status = {
  state: 'running', language: 'de',
  playtime: { running: true, active: 8, done: 312, total: 1204, progress: 0.269, eta: '3 Tage' },
  achievements: { running: false, active: 0, unlocked: 5210, total: 9800 },
  free: { running: true, claimed_session: 4, waiting: 10 },
}
const BAND = {
  plugin: 'steam-idle', component: 'AbovePrompt',
  props: { hasSurvey: false, isCollapsed: false, isWorking: false, maxRows: 10, bodyColumns: 120, scroll: { offset: 0, bodyRows: 10 }, view: {} },
} as const

test('the line goes on through closing and updating the program', async ($, on) => {
  const clock = mock.clock(on)
  mock.store(on)
  let now: Status = RUNNING
  on('command.register', () => ({ value: { command: 'sia-bar' } }))
  on('process.run', () => ({ value: { exitCode: 0, stdout: JSON.stringify(now) + '\n', stderr: '', isStdoutTruncated: false, isStderrTruncated: false } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  await $.session.start({ cwd: '/', surface: 'desktop', isInteractive: true })
  await clock.advance(0)
  const text = async (surface: 'terminal' | 'desktop') => {
    const ui = await $.ui.mount({ ...BAND, surface })
    const found = (await ui.findAll({ type: 'Text' })).map(t => t.text).join('\n')
    await ui.unmount()
    return found
  }
  for (const surface of ['terminal', 'desktop'] as const) {
    expect(await text(surface)).toContain('Steam Idle Automation geladen und läuft')
    expect(await text(surface)).toContain('26 % (312/1.204) · 8 gerade · ⏳ 3 Tage')
  }
  now = { state: 'closed', locale: 'en-US' }
  await clock.advance(15_000)
  expect(await text('desktop')).toContain('verbindet sich von selbst wieder') // still the program's language
  now = RUNNING
  await clock.advance(15_000)
  expect(await text('desktop')).toContain('geladen und läuft')
})

test('all 36 languages and the dialects have every word', () => {
  expect(Object.keys(WORDS).length).toBe(36 + Object.keys(DIALECT_OF).length)
  for (const words of Object.values(WORDS)) {
    for (const word of Object.values(words)) expect(word.length > 0).toBe(true)
    expect(words.now).toContain('{n}')
    expect(words.claimed).toContain('{n}')
  }
  expect(['de-AT', 'zh-Hant-HK', 'pt', 'pt_BR', 'pt_PT', 'pt-AO', 'es-ES', 'es_MX', 'es-419', 'xx', undefined].map(languageOf)).toEqual(
    ['de', 'zh-TW', 'pt-BR', 'pt-BR', 'pt-PT', 'pt-PT', 'es', 'es-419', 'es-419', 'en', 'en'])
})

test('a dialect only for who asks for one', () => {
  for (const [dialect, language] of Object.entries(DIALECT_OF)) {
    expect(wordsFor({ state: 'closed', locale: `${dialect}-DE` }, DEFAULTS)[1]).toBe(language)
    expect(wordsFor({ state: 'closed', locale: 'fr-FR' }, DEFAULTS, dialect)[1]).toBe(dialect)
    expect(wordsFor({ state: 'closed' }, { ...DEFAULTS, language: dialect })[1]).toBe(dialect)
  }
})

test('options', () => {
  expect(change(DEFAULTS, 'interval 1')?.interval).toBe(5)
  expect(change(DEFAULTS, 'free off')?.free).toBe(false)
  expect(change(DEFAULTS, 'language PT-br')?.language).toBe('pt-BR')
  expect(change(DEFAULTS, 'nonsense')).toBe(null)
  expect(readOptions({ interval: 'x', compact: true })).toEqual({ ...DEFAULTS, compact: true })
  expect(lineFor({ state: 'closed' }, { ...DEFAULTS, closed: false })).toBe(null)
  expect(lineFor({ state: 'cloud' }, DEFAULTS)).toBe(null)
  expect(lineFor(RUNNING, { ...DEFAULTS, show: false })).toBe(null)
  expect(lineFor({ state: 'running' }, DEFAULTS)?.parts).toEqual([])
})
