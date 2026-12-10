import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:url_launcher/url_launcher.dart';

import '../about/bug_mail.dart';
import '../theme.dart';
import 'toast.dart';

/// Opens a link outside the app; tests put their own here.
Future<bool> Function(Uri) openLink = launchUrl;

/// The version, a way to report a bug, and the open source licenses.
class AboutSection extends StatefulWidget {
  const AboutSection({super.key});

  @override
  State<AboutSection> createState() => _AboutSectionState();
}

class _AboutSectionState extends State<AboutSection> {
  var _version = '';

  @override
  void initState() {
    super.initState();
    PackageInfo.fromPlatform().then((p) {
      if (mounted) setState(() => _version = p.version);
    }, onError: (_) {});
  }

  Future<void> _reportBug() async {
    final mail = bugMail(version: _version, platform: kIsWeb ? 'web' : defaultTargetPlatform.name);
    var sent = false;
    try {
      sent = await openLink(mail);
    } on Object {
      sent = false;
    }
    if (sent || !mounted) return;
    await showTincanDialog<void>(
      context,
      (d) => Dialog(
        child: Container(
          width: 420,
          padding: const EdgeInsets.all(24),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const Text('Report a bug', style: TextStyle(fontSize: 18, fontWeight: FontWeight.w700)),
              const SizedBox(height: 6),
              Text('No mail app was found. Write to us from any device:',
                  style: TextStyle(fontSize: 12.5, height: 1.5, color: TincanColors.of(d).inkMuted)),
              const SizedBox(height: 10),
              const SelectableText(bugAddress, style: TextStyle(fontSize: 15, fontWeight: FontWeight.w600)),
              const SizedBox(height: 18),
              Row(mainAxisAlignment: MainAxisAlignment.end, children: [
                TextButton(onPressed: () => Navigator.pop(d), child: const Text('Close')),
                const SizedBox(width: 8),
                FilledButton(
                  autofocus: true,
                  onPressed: () {
                    Clipboard.setData(const ClipboardData(text: bugAddress));
                    Navigator.pop(d);
                  },
                  child: const Text('Copy'),
                ),
              ]),
            ],
          ),
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    final tc = TincanColors.of(context);
    return Column(
      mainAxisSize: MainAxisSize.min,
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          _version.isEmpty ? 'Tincan' : 'Tincan $_version',
          key: const Key('appVersion'),
          style: TextStyle(fontSize: 12.5, height: 1.45, color: tc.inkMuted),
        ),
        const SizedBox(height: 8),
        Row(children: [
          Expanded(
            child: OutlinedButton.icon(
              key: const Key('reportBug'),
              onPressed: _reportBug,
              icon: const Icon(Icons.bug_report_outlined, size: 16),
              label: const Text('Report a bug', style: TextStyle(fontSize: 12.5)),
            ),
          ),
          const SizedBox(width: 8),
          Expanded(
            child: OutlinedButton.icon(
              key: const Key('licenses'),
              onPressed: () => showLicensePage(
                context: context,
                applicationName: 'Tincan',
                applicationVersion: _version,
              ),
              icon: const Icon(Icons.article_outlined, size: 16),
              label: const Text('Licenses', style: TextStyle(fontSize: 12.5)),
            ),
          ),
        ]),
      ],
    );
  }
}
