package io.github.rheinwolf.steamidle.remote.core

/**
 * The search rules of the tables on the PC (src/steam_idle/column_filter.py): words in any order, `!word`, `>5`, `<=5`, `=5`,
 * `5..10` on the first number, `a | b`.
 */
object ColumnFilter {
    private const val N = "-?\\d+(?:[.,]\\d+)?"
    private val number = Regex(N)
    private val compare = Regex("^(>=|<=|>|<|=)\\s*($N)$")
    private val range = Regex("^($N)\\s*\\.\\.\\s*($N)$")
    private val thousands = Regex("(?<=\\d)[,\u00a0\u202f ](?=\\d{3}\\b)")
    private val rules = Regex("[!<>=|]|\\.\\.")

    /** A plain word is searched by the PC itself, these rules by the phone. */
    fun isRule(query: String) = rules.containsMatchIn(query)

    private fun num(s: String) = s.replace(',', '.').toDouble()
    fun firstNumber(value: String): Double? = number.find(value.replace(thousands, ""))?.let { num(it.value) }

    private fun one(query: String, value: String): Boolean {
        val q = query.trim()
        if (q.isEmpty()) return true
        compare.find(q)?.let { m ->
            val n = firstNumber(value) ?: return false
            val x = num(m.groupValues[2])
            return when (m.groupValues[1]) { ">" -> n > x; "<" -> n < x; ">=" -> n >= x; "<=" -> n <= x; else -> n == x }
        }
        range.find(q)?.let { m ->
            val n = firstNumber(value) ?: return false
            val (a, b) = listOf(num(m.groupValues[1]), num(m.groupValues[2])).sorted()
            return n in a..b
        }
        if (q.length > 1 && q[0] == '!') {
            val rest = q.drop(1).trim()
            if (compare.matches(rest) || range.matches(rest)) return !one(rest, value)
        }
        val hay = value.lowercase()
        return q.lowercase().split(Regex("\\s+")).all { w -> if (w.length > 1 && w[0] == '!') w.drop(1) !in hay else w in hay }
    }

    fun matches(query: String, value: String): Boolean {
        val parts = query.split('|').filter { it.isNotBlank() }
        return parts.isEmpty() || parts.any { one(it, value) }
    }
}
