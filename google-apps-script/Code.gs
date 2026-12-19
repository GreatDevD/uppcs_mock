/**
 * UPPCS Mock Tests: Google Sheets storage.
 *
 * Paste this whole file into Extensions → Apps Script of your Google Sheet,
 * then Deploy → New deployment → Web app (Execute as: Me, Who has access: Anyone).
 * Copy the Web app URL into config.json in the GitHub repository.
 *
 * PIN: in Apps Script open Project Settings (gear icon) → Script Properties →
 * Add script property, name PIN, value = your PIN (6 or more characters).
 * Every request must carry this PIN; without it nothing is read or written.
 *
 * The script creates three tabs:
 *   Attempts   – one row per attempt (score, time, breakdowns)
 *   Responses  – one row per question of every attempt
 *   NoteStatus – one row per person per notes page (read / revise later)
 */

var ATTEMPTS = 'Attempts';
var RESPONSES = 'Responses';
var ATT_HEAD = ['submittedOn', 'user', 'id', 'testId', 'file', 'title', 'kind', 'attemptNo', 'score', 'max', 'correct', 'wrong', 'skipped', 'total', 'accuracy', 'timeSec', 'durationMin', 'autoSubmitted', 'marksPerQuestion', 'negativeFraction', 'startedAt', 'submittedAt', 'bySubject', 'byType'];
var RES_HEAD = ['submittedOn', 'user', 'attemptId', 'testId', 'title', 'no', 'type', 'subject', 'selected', 'correctAnswer', 'status', 'markedForReview', 'visited', 'timeSpentSec'];
var NOTES = 'NoteStatus';
var NOTE_HEAD = ['updatedOn', 'user', 'path', 'read', 'revise', 'updatedAt'];
var TEXT_COLS = ['path', 'user', 'id', 'testId', 'file', 'title', 'attemptId', 'selected', 'correctAnswer', 'bySubject', 'byType'];

function sheet_(name, head) {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(name);
  if (!sh) {
    sh = ss.insertSheet(name);
    sh.appendRow(head);
    sh.setFrozenRows(1);
    sh.getRange(1, 1, 1, head.length).setFontWeight('bold');
    head.forEach(function (h, i) {
      if (TEXT_COLS.indexOf(h) >= 0) sh.getRange(2, i + 1, sh.getMaxRows() - 1, 1).setNumberFormat('@');
    });
    return sh;
  }
  // Sheets made by an older version of this script: add any missing columns at the end.
  var have = sh.getRange(1, 1, 1, Math.max(1, sh.getLastColumn())).getValues()[0].map(String);
  var missing = head.filter(function (h) { return have.indexOf(h) < 0; });
  if (missing.length) {
    sh.getRange(1, have.length + 1, 1, missing.length).setValues([missing]).setFontWeight('bold');
  }
  return sh;
}

function header_(sh) {
  return sh.getRange(1, 1, 1, sh.getLastColumn()).getValues()[0].map(String);
}

function rows_(sh) {
  var v = sh.getDataRange().getValues();
  var head = v.shift();
  return v.map(function (r) {
    var o = {};
    head.forEach(function (k, i) { o[k] = r[i]; });
    return o;
  });
}

function json_(o) {
  return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON);
}

function parse_(s) {
  try { return s ? JSON.parse(s) : {}; } catch (e) { return {}; }
}

function cleanAttempt_(r) {
  return {
    user: String(r.user || ''), id: String(r.id), testId: String(r.testId), file: String(r.file), title: String(r.title), kind: String(r.kind),
    attemptNo: Number(r.attemptNo) || 1, score: Number(r.score), max: Number(r.max),
    correct: Number(r.correct), wrong: Number(r.wrong), skipped: Number(r.skipped), total: Number(r.total),
    accuracy: Number(r.accuracy), timeSec: Number(r.timeSec), durationMin: Number(r.durationMin),
    autoSubmitted: r.autoSubmitted === true || r.autoSubmitted === 'TRUE',
    marksPerQuestion: Number(r.marksPerQuestion), negativeFraction: Number(r.negativeFraction),
    startedAt: Number(r.startedAt), submittedAt: Number(r.submittedAt),
    bySubject: parse_(r.bySubject), byType: parse_(r.byType)
  };
}

function cleanResponse_(r) {
  return {
    no: Number(r.no), type: String(r.type), subject: String(r.subject),
    selected: r.selected === '' ? null : String(r.selected), correctAnswer: String(r.correctAnswer),
    status: String(r.status), markedForReview: r.markedForReview === true || r.markedForReview === 'TRUE',
    visited: r.visited === true || r.visited === 'TRUE', timeSpentSec: Number(r.timeSpentSec) || 0
  };
}

// ===== PIN check =====
// After 15 wrong PINs within 15 minutes, all requests are refused for 15 minutes.
function checkPin_(pin) {
  var real = PropertiesService.getScriptProperties().getProperty('PIN');
  if (!real) return { ok: false, code: 'no_pin', error: 'No PIN is set up in the Apps Script yet (Project Settings → Script Properties → PIN).' };
  var cache = CacheService.getScriptCache();
  var fails = Number(cache.get('pin_fails') || 0);
  if (fails >= 15) return { ok: false, code: 'locked', error: 'Too many wrong PINs. Try again in 15 minutes.' };
  if (String(pin || '') !== String(real)) {
    cache.put('pin_fails', String(fails + 1), 900);
    return { ok: false, code: 'bad_pin', error: 'Wrong PIN.' };
  }
  return null;
}

function bool_(v) { return v === true || v === 'TRUE' || v === 'true'; }

function notes_(user) {
  return rows_(sheet_(NOTES, NOTE_HEAD))
    .filter(function (r) { return String(r.user) === String(user || ''); })
    .map(function (r) { return { path: String(r.path), read: bool_(r.read), revise: bool_(r.revise), updatedAt: Number(r.updatedAt) || 0 }; });
}

function setNote_(b) {
  if (!b.user || !b.path) return { ok: false, error: 'Missing user or page' };
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var sh = sheet_(NOTES, NOTE_HEAD);
    var head = header_(sh);
    var values = sh.getDataRange().getValues();
    var ui = head.indexOf('user'), pi = head.indexOf('path');
    var now = Date.now();
    var rec = { updatedOn: Utilities.formatDate(new Date(now), Session.getScriptTimeZone(), 'yyyy-MM-dd HH:mm'), user: String(b.user), path: String(b.path), read: !!b.read, revise: !!b.revise, updatedAt: now };
    var row = head.map(function (k) { return rec[k] == null ? '' : rec[k]; });
    for (var i = 1; i < values.length; i++) {
      if (String(values[i][ui]) === rec.user && String(values[i][pi]) === rec.path) {
        sh.getRange(i + 1, 1, 1, head.length).setValues([row]);
        return { ok: true };
      }
    }
    sh.appendRow(row);
    return { ok: true };
  } finally {
    lock.releaseLock();
  }
}

function read_(p) {
  if (p.action === 'notes') return { ok: true, notes: notes_(p.user) };
  if (p.action === 'ping') {
    return { ok: true, sheet: SpreadsheetApp.getActiveSpreadsheet().getName() };
  }
  if (p.action === 'attempt') {
    var a = rows_(sheet_(ATTEMPTS, ATT_HEAD)).filter(function (r) { return String(r.id) === String(p.id); })[0];
    if (!a) return { ok: false, error: 'Attempt not found' };
    var out = cleanAttempt_(a);
    out.responses = rows_(sheet_(RESPONSES, RES_HEAD))
      .filter(function (r) { return String(r.attemptId) === String(p.id); })
      .map(cleanResponse_);
    return { ok: true, attempt: out };
  }
  return { ok: true, attempts: rows_(sheet_(ATTEMPTS, ATT_HEAD)).map(cleanAttempt_) };
}

function save_(a) {
  if (!a || !a.id || !a.testId || !Array.isArray(a.responses)) return { ok: false, error: 'Invalid attempt' };
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var att = sheet_(ATTEMPTS, ATT_HEAD);
    var existing = rows_(att);
    var dup = existing.filter(function (r) { return String(r.id) === String(a.id); })[0];
    if (dup) return { ok: true, attemptNo: Number(dup.attemptNo), duplicate: true };

    var user = String(a.user || '');
    var attemptNo = existing.filter(function (r) { return String(r.testId) === String(a.testId) && String(r.user || '') === user; }).length + 1;
    var tz = Session.getScriptTimeZone();
    var on = Utilities.formatDate(new Date(Number(a.submittedAt) || Date.now()), tz, 'yyyy-MM-dd HH:mm');

    var rec = {};
    Object.keys(a).forEach(function (k) { rec[k] = a[k]; });
    rec.submittedOn = on;
    rec.attemptNo = attemptNo;
    rec.bySubject = JSON.stringify(a.bySubject || {});
    rec.byType = JSON.stringify(a.byType || {});
    att.appendRow(header_(att).map(function (k) { return rec[k] == null ? '' : rec[k]; }));

    var res = sheet_(RESPONSES, RES_HEAD);
    var resHead = header_(res);
    var rows = a.responses.map(function (r) {
      var o = { submittedOn: on, user: user, attemptId: a.id, testId: a.testId, title: a.title };
      Object.keys(r).forEach(function (k) { o[k] = r[k]; });
      return resHead.map(function (k) { return o[k] == null ? '' : o[k]; });
    });
    if (rows.length) res.getRange(res.getLastRow() + 1, 1, rows.length, resHead.length).setValues(rows);

    return { ok: true, attemptNo: attemptNo };
  } finally {
    lock.releaseLock();
  }
}

// Requests come only as POST, so the PIN never appears in a web address.
function doPost(e) {
  try {
    var body = JSON.parse(e.postData.contents);
    var bad = checkPin_(body.pin);
    if (bad) return json_(bad);
    if (body.action === 'save') return json_(save_(body.attempt));
    if (body.action === 'note') return json_(setNote_(body));
    return json_(read_(body));
  } catch (err) {
    return json_({ ok: false, error: String(err) });
  }
}

function doGet() {
  return json_({ ok: false, code: 'use_post', error: 'This web app only answers the UPPCS mock test site.' });
}
