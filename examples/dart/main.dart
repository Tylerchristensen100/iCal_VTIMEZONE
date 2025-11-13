import 'dart:convert';
import 'dart:io';

const filename = 'timezones.json.gz';

Map<String, String> _tzMap = {};

Map<String, String> _openTimezoneFile() {
  try {
    final file = File(filename);
    if (!file.existsSync()) {
      throw Exception('The file $filename was not found.');
    }

    final compressedData = file.readAsBytesSync();
    final decompressed = utf8.decode(gzip.decode(compressedData));
    return Map<String, String>.from(jsonDecode(decompressed));
  } catch (e) {
    throw Exception('Error reading or decoding the file: $e');
  }
}


String getTimezone(String tzid) {
  if (_tzMap.isEmpty) {
    _tzMap = _openTimezoneFile();
  }

  if (_tzMap.containsKey(tzid)) {
    return _tzMap[tzid]!;
  } else {
    throw Exception('Timezone ID $tzid not found.');
  }
}


void main() {
  try {
    final tzid = 'America/New_York';
    final timezoneData = getTimezone(tzid);
    print('Timezone Data for $tzid:\n$timezoneData');

    final invalidTzid = 'Invalid/Timezone';
    final invalidTimezoneData = getTimezone(invalidTzid);
    print('Timezone Data for $invalidTzid:\n$invalidTimezoneData');
  } catch (e) {
    print('Error: $e');
  }
}
