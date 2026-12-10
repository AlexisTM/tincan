const bugAddress = 'tincan@aukmind.com';

/// The mail "Report a bug" opens with. Says which build wrote it, never who you talk to.
Uri bugMail({required String version, required String platform}) {
  final body = 'What happened, and what did you expect?\n\n\n--\nTincan $version · $platform';
  // Built by hand: Uri's query encoding writes spaces as "+", which mail apps show as is.
  return Uri.parse(
      'mailto:$bugAddress?subject=${Uri.encodeComponent('Tincan bug ($version)')}&body=${Uri.encodeComponent(body)}');
}
