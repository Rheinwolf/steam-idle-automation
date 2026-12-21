// The status line of the Claude plugin: "● Steam Idle Automation loaded and running" and a small overview.
//
// It asks the bridge (server/index.js --status) from time to time. The bridge never starts the program and
// says "closed" when nobody answers, so closing or updating the program only changes the words of the line;
// the next look finds the program again by itself.
import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Options, Status } from '../types'
import { change, DEFAULTS, helpFor, lineFor, readOptions, wordsFor } from './view.ts'

const statusAtom = atom({ plugin: 'steam-idle', key: 'status' } as const, null)
const optionsAtom = atom({ plugin: 'steam-idle', key: 'options' } as const, DEFAULTS)
const COMMAND = 'sia-bar'

let remembered: string | undefined // the program's language, for the time it is closed
let looking = false
let timer: { cancel: () => void } | undefined

async function look($: EngineInterface) {
  if (looking) return
  looking = true
  try {
    const { stdout } = await $.process.run(['node', `${$.plugin.root}/server/index.js`, '--status'], { timeoutMs: 10_000 })
    const status = JSON.parse(stdout) as Status
    if (status.language && status.language !== remembered) {
      remembered = status.language
      await $.store.set('language', remembered)
    }
    if (JSON.stringify(status) !== JSON.stringify(await read($, statusAtom))) await update($, statusAtom, () => status)
  } catch {
    // Node missing or too slow: keep the last line, the next look tries again.
  } finally {
    looking = false
  }
}

async function start($: EngineInterface) {
  timer?.cancel()
  timer = undefined
  const options = await read($, optionsAtom)
  if (!options.show) return
  await look($)
  if ((await read($, statusAtom))?.state === 'cloud') return // not the user's PC: nothing to show, ever
  timer = $.clock.every(options.interval * 1000, () => void look($))
}

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const stored = readOptions(await $.store.get('options'))
    const lang = await $.store.get('language')
    if (typeof lang === 'string') remembered = lang
    await update($, optionsAtom, () => stored)
    await $.command.register({ name: COMMAND, description: wordsFor(null, stored, remembered)[0].about })
    void start($)
    return next(e)
  })

  on('command.run', { command: COMMAND }, async ($, e) => {
    const before = await read($, optionsAtom)
    const after: Options | null = change(before, e.args ?? '')
    const status = await read($, statusAtom)
    if (!after) return { text: helpFor(before, wordsFor(status, before, remembered)[0]), isTextDisplayOnly: true }
    await update($, optionsAtom, () => after)
    await $.store.set('options', after)
    void start($)
    return { text: wordsFor(status, after, remembered)[0].saved, isTextDisplayOnly: true }
  })

  // /sia-reload, or Claude looking by itself: the line follows at once instead of at the next look.
  on('tool.call', { tool: /steam-idle.*__check_connection$/ }, async ($, e, next) => {
    const result = await next(e)
    void start($)
    return result
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const line = lineFor(await read($, statusAtom), await read($, optionsAtom), remembered)
    if (e.props.hasSurvey || line === null) return next(e)
    const { Box, Text } = $.ui.resolve(e)
    return (
      <Box flexDirection="column">
        <Text wrap="truncate">
          <Text color={line.color}>●</Text> <Text bold>Steam Idle Automation</Text> <Text dimColor>{line.title}</Text>
        </Text>
        {line.parts.length > 0 && <Text dimColor wrap="truncate">{line.parts.join('   ')}</Text>}
      </Box>
    )
  })
}
