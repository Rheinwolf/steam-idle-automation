import 'package:flutter/material.dart';

import 'core/ach_reach.dart';
import 'theme.dart';

/// v4.6.4: the table "what is possible" above the list of the achievements view.
class ReachCard extends StatelessWidget {
  const ReachCard(this.table, this.palette, {super.key});
  final ReachTable table;
  final AppPalette palette;

  @override
  Widget build(BuildContext context) {
    final p = palette;
    final small = TextStyle(color: p.muted, fontSize: 11.5, height: 1.35);
    Widget cell(String text, int column, {bool head = false}) => Padding(
          padding: EdgeInsets.fromLTRB(column == 0 ? 0 : 22, 2, 0, 2),
          child: Text(text,
              textAlign: column == 0 ? TextAlign.start : TextAlign.end,
              style: head
                  ? small
                  : TextStyle(color: p.text, fontSize: 12.5, fontFeatures: const [FontFeature.tabularFigures()])),
        );
    // a sentence instead of numbers ("needs the Steam catalog") stands below the table
    bool sentence(List<String> r) => r.length > 2 && r.skip(2).every((c) => c.isEmpty);
    final missing = [for (final r in table.rows) if (sentence(r)) '${r[0]}: ${r[1]}'];
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
      decoration: BoxDecoration(
        color: p.surface,
        borderRadius: BorderRadius.circular(p.cardRadius),
        border: Border.all(color: p.cardBorder),
      ),
      child: Wrap(
        spacing: 30,
        runSpacing: 4,
        children: [
          SingleChildScrollView(
            scrollDirection: Axis.horizontal,
            child: Table(
              defaultColumnWidth: const IntrinsicColumnWidth(),
              children: [
                TableRow(children: [for (final (i, c) in table.head.indexed) cell(c, i, head: true)]),
                for (final r in table.rows)
                  if (!sentence(r)) TableRow(children: [for (final (i, c) in r.indexed) cell(c, i)]),
              ],
            ),
          ),
          if (missing.isNotEmpty || table.notes.isNotEmpty)
            ConstrainedBox(
              constraints: const BoxConstraints(maxWidth: 460),
              child: Text([...missing, ...table.notes].join('\n'), style: small),
            ),
        ],
      ),
    );
  }
}
