/** What `server/index.js --status` prints. */
export type Status = {
  /** running · closed (not open, or being updated) · busy · off (not connected yet) · key (key changed) · cloud */
  state: 'running' | 'closed' | 'busy' | 'off' | 'key' | 'cloud'
  language?: string
  /** Language of the computer. */
  locale?: string
  playtime?: { running?: boolean; standby?: boolean; active?: number; done?: number; total?: number; progress?: number; eta?: string }
  achievements?: { running?: boolean; standby?: boolean; active?: number; unlocked?: number; total?: number }
  free?: { running?: boolean; claimed_session?: number; waiting?: number }
}

/** The options of the line, kept across sessions; changed with /sia-bar. */
export type Options = {
  show: boolean
  compact: boolean
  /** Also show the line while the program is closed or not connected. */
  closed: boolean
  playtime: boolean
  achievements: boolean
  free: boolean
  eta: boolean
  /** Seconds between two looks. */
  interval: number
  /** "auto" = the language of the program (the computer's until the program has answered once). */
  language: string
}

declare module 'claude-code' {
  interface PluginState {
    'steam-idle': { status: Status | null; options: Options }
  }
}
