// Theme preview: a <select data-preview> switches the page's theme as soon as another option is picked. Only the
// form's Save keeps it; the next page load shows the saved theme again. An empty value previews data-default.
(function () {
  "use strict";
  document.addEventListener("change", (e) => {
    const sel = e.target;
    if (!sel.matches || !sel.matches("select[data-preview]")) return;
    const opt = sel.selectedOptions[0];
    document.documentElement.dataset.theme = sel.value || sel.dataset.default;
    const meta = document.querySelector('meta[name="theme-color"]');
    if (meta && opt && opt.dataset.color) meta.content = opt.dataset.color;
  });
})();
