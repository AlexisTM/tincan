import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';

/// What Tincan ships without a Dart package carrying its license.
const bundledLicenses = {
  'Schibsted Grotesk': 'schibsted-grotesk.txt',
  'IBM Plex Mono': 'ibm-plex-mono.txt',
  'libmdk': 'mdk.txt',
  'FFmpeg': 'ffmpeg.txt',
  'libc++': 'libcxx.txt',
};

/// go.txt holds one `=== <module>` section per Go module in the bridge; see tool/go_licenses.py.
Iterable<LicenseEntry> goLicenses(String text) sync* {
  for (final part in text.split(RegExp(r'^=== ', multiLine: true))) {
    final nl = part.indexOf('\n');
    if (nl <= 0) continue;
    yield LicenseEntryWithLineBreaks([part.substring(0, nl)], part.substring(nl + 1).trim());
  }
}

void addBundledLicenses() => LicenseRegistry.addLicense(() async* {
      for (final MapEntry(key: name, value: file) in bundledLicenses.entries) {
        yield LicenseEntryWithLineBreaks([name], await rootBundle.loadString('assets/licenses/$file'));
      }
      yield* Stream.fromIterable(goLicenses(await rootBundle.loadString('assets/licenses/go.txt')));
    });
