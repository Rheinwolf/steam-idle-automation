import 'package:flutter/material.dart';

import 'core/l10n.dart';
import 'core/picture_finder.dart';
import 'core/picture_texts.dart';
import 'theme.dart';
import 'unlock_pacing_card.dart' show paceT;

String pictureT(String key) => tr(kPictureDe[key] ?? key);

/// v4.1.1, inside the cache card: where missing game pictures come from.
class PictureSourcesCard extends StatefulWidget {
  const PictureSourcesCard({
    super.key,
    required this.palette,
    required this.options,
    required this.sgdbKey,
    required this.keyRefused,
    required this.fromSteamGridDb,
    required this.onChanged,
    required this.openUrl,
  });

  final AppPalette palette;
  final Map<String, Object> options;
  final TextEditingController sgdbKey;
  final bool keyRefused;
  final int fromSteamGridDb;
  final ValueChanged<Map<String, Object>> onChanged;
  final void Function(String url) openUrl;

  @override
  State<PictureSourcesCard> createState() => _PictureSourcesCardState();
}

class _PictureSourcesCardState extends State<PictureSourcesCard> {
  bool _advanced = false;

  void _set(String key, Object value) => widget.onChanged(PictureFinder.normalize({...widget.options, key: value}));

  Widget _switch(String key, {bool enabled = true}) {
    final p = widget.palette;
    return SwitchListTile(
      key: ValueKey(key),
      contentPadding: EdgeInsets.zero,
      dense: true,
      activeThumbColor: p.accent,
      value: widget.options[key] == true,
      onChanged: enabled ? (v) => _set(key, v) : null,
      title: Text(pictureT(key), style: TextStyle(color: enabled ? p.text : p.muted, fontSize: 12.5)),
    );
  }

  @override
  Widget build(BuildContext context) {
    final p = widget.palette;
    final on = widget.options['pic_sgdb'] == true;
    final style = '${widget.options['pic_sgdb_style']}';
    final small = TextStyle(color: p.muted, fontSize: 11.5, height: 1.35);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(pictureT('pic_hint'), style: small),
      _switch('pic_sgdb'),
      if (on) ...[
        Row(children: [
          Expanded(
            child: TextField(
              key: const ValueKey('sgdb_key'),
              controller: widget.sgdbKey,
              obscureText: true,
              onChanged: (_) => widget.onChanged(widget.options),
              style: TextStyle(color: p.text, fontSize: 12.5),
              decoration: InputDecoration(labelText: pictureT('sgdb_key'), isDense: true),
            ),
          ),
          const SizedBox(width: 8),
          Flexible(
            child: OutlinedButton(
              key: const ValueKey('sgdb_get_key'),
              onPressed: () => widget.openUrl(kSteamGridDbKeyPage),
              child: Text(pictureT('sgdb_get_key'), style: const TextStyle(fontSize: 12)),
            ),
          ),
        ]),
        const SizedBox(height: 4),
        Text(pictureT('sgdb_key_hint'), style: small),
        if (widget.keyRefused)
          Text(pictureT('pic_err_key'),
              key: const ValueKey('sgdb_refused'), style: TextStyle(color: p.warning, fontSize: 12)),
        if (widget.fromSteamGridDb > 0)
          Text('SteamGridDB: ${widget.fromSteamGridDb}', style: TextStyle(color: p.accentSecondary, fontSize: 12)),
      ],
      TextButton.icon(
        key: const ValueKey('pictures_advanced'),
        onPressed: () => setState(() => _advanced = !_advanced),
        icon: Icon(_advanced ? Icons.expand_less_rounded : Icons.expand_more_rounded, color: p.accent, size: 18),
        label: Text(paceT('pace_advanced'), style: TextStyle(color: p.accent, fontSize: 12)),
      ),
      if (_advanced) ...[
        _switch('pic_steam_lookup'),
        Padding(
          padding: const EdgeInsets.symmetric(vertical: 6),
          child: DropdownButtonFormField<String>(
            key: ValueKey('pic_sgdb_style $style'),
            initialValue: style,
            isExpanded: true,
            dropdownColor: p.surface,
            style: TextStyle(color: p.text, fontSize: 12.5),
            decoration: InputDecoration(isDense: true, labelText: pictureT('pic_sgdb_style')),
            items: [
              for (final s in kPictureStyles)
                DropdownMenuItem(value: s, child: Text(pictureT('pic_style_$s'), overflow: TextOverflow.ellipsis)),
            ],
            onChanged: on ? (v) => _set('pic_sgdb_style', v ?? 'any') : null,
          ),
        ),
        _switch('pic_sgdb_humor', enabled: on),
        _switch('pic_sgdb_nsfw', enabled: on),
        Row(children: [
          SizedBox(
            width: 84,
            child: TextFormField(
              key: const ValueKey('pic_retry_days'),
              initialValue: '${widget.options['pic_retry_days']}',
              keyboardType: TextInputType.number,
              style: TextStyle(color: p.text, fontSize: 12.5),
              decoration: const InputDecoration(isDense: true),
              onChanged: (v) {
                final n = int.tryParse(v.trim());
                if (n != null) _set('pic_retry_days', n);
              },
            ),
          ),
          const SizedBox(width: 10),
          Expanded(child: Text(pictureT('pic_retry_days'), style: TextStyle(color: p.text, fontSize: 12))),
        ]),
      ],
    ]);
  }
}
