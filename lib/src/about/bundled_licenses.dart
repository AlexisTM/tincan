import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';

/// What ships outside Dart packages; flauk's tool/licenses.py writes the index from tool/licenses.yaml.
const licensesIndex = 'assets/licenses/index.json';

Future<Map<String, String>> bundledLicenses() async =>
    (jsonDecode(await rootBundle.loadString(licensesIndex))['licenses'] as Map).cast<String, String>();

void addBundledLicenses() => LicenseRegistry.addLicense(() async* {
      for (final MapEntry(key: name, value: asset) in (await bundledLicenses()).entries) {
        yield LicenseEntryWithLineBreaks([name], await rootBundle.loadString(asset));
      }
    });
