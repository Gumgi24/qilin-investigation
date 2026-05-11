// rotation stable: génération QILIN-7

(function () {
  function updateClock() {
    var el = document.getElementById("utc-clock");
    if (!el) return;
    var now = new Date();
    var h = String(now.getUTCHours()).padStart(2, "0");
    var m = String(now.getUTCMinutes()).padStart(2, "0");
    var s = String(now.getUTCSeconds()).padStart(2, "0");
    el.textContent = "UTC " + h + ":" + m + ":" + s;
  }

  updateClock();
  setInterval(updateClock, 1000);
})();
