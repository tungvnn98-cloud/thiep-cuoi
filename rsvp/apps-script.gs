/**
 * Nhận xác nhận tham dự từ website và ghi vào Google Sheet.
 * Cách dùng: xem README.md, mục 2.
 */
var SHEET_NAME = "Xác nhận";

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    var ss = SpreadsheetApp.getActiveSpreadsheet();
    var sheet = ss.getSheetByName(SHEET_NAME) || ss.insertSheet(SHEET_NAME);
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(["Thời gian", "Họ và tên", "Số người", "Bữa tiệc", "Bản web"]);
      sheet.setFrozenRows(1);
    }
    var p = e.parameter || {};
    sheet.appendRow([
      new Date(),
      String(p.ten || "").slice(0, 120),
      Number(p.soNguoi) || "",
      String(p.ben || "").slice(0, 80),
      p.ban === "b" ? "B (nhà gái 17:00 Thứ Bảy)" : "A (nhà gái 09:00 Chủ Nhật)"
    ]);
    return ContentService.createTextOutput("ok");
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return ContentService.createTextOutput("RSVP endpoint đang chạy.");
}
