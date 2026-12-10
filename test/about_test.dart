import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:package_info_plus/package_info_plus.dart';
import 'package:tincan/src/about/bug_mail.dart';
import 'package:tincan/src/about/bundled_licenses.dart';
import 'package:tincan/src/theme.dart';
import 'package:tincan/src/ui/about_section.dart';

void main() {
  setUp(() {
    PackageInfo.setMockInitialValues(
        appName: 'Tincan', packageName: 'tincan', version: '1.0.0', buildNumber: '9', buildSignature: '');
  });
  tearDown(() => openLink = (_) async => false);

  Future<void> open(WidgetTester tester) async {
    await tester.pumpWidget(MaterialApp(theme: tincanTheme(), home: const Scaffold(body: AboutSection())));
    await tester.pumpAndSettle();
  }

  test('the bug mail goes to tincan@aukmind.com with the version', () {
    final u = bugMail(version: '1.0.0', platform: 'android');
    expect(u.scheme, 'mailto');
    expect(u.path, 'tincan@aukmind.com');
    expect('$u', contains('subject=Tincan%20bug%20(1.0.0)'));
  });

  testWidgets('Report a bug opens a mail with the version', (tester) async {
    Uri? sent;
    openLink = (u) async {
      sent = u;
      return true;
    };
    await open(tester);
    expect(find.text('Tincan 1.0.0'), findsOneWidget);
    await tester.tap(find.byKey(const Key('reportBug')));
    await tester.pumpAndSettle();
    expect(sent?.path, 'tincan@aukmind.com');
    expect(find.byType(Dialog), findsNothing);
  });

  testWidgets('without a mail app the address is shown to copy', (tester) async {
    await open(tester);
    await tester.tap(find.byKey(const Key('reportBug')));
    await tester.pumpAndSettle();
    expect(find.widgetWithText(Dialog, 'tincan@aukmind.com'), findsOneWidget);
  });

  testWidgets('Licenses opens the license page', (tester) async {
    await open(tester);
    await tester.tap(find.byKey(const Key('licenses')));
    await tester.pumpAndSettle();
    expect(find.byType(LicensePage), findsOneWidget);
  });

  test('go.txt splits into one entry per module', () {
    final e = goLicenses('=== a/b\nMIT\n=== Go standard library\nBSD\nline 2\n').toList();
    expect([for (final l in e) l.packages.single], ['a/b', 'Go standard library']);
  });

  test('every bundled license loads, Go modules included', () async {
    TestWidgetsFlutterBinding.ensureInitialized();
    addBundledLicenses();
    final names = {await for (final l in LicenseRegistry.licenses) ...l.packages};
    expect(names, containsAll([...bundledLicenses.keys, 'Go standard library', 'tailscale.com', 'github.com/tailscale/tailcat']));
  });
}
