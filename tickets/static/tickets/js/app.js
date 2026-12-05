(function () {
  var dlg = document.getElementById("detail");
  if (!dlg) return;
  var $ = function (id) { return document.getElementById(id); };

  document.querySelectorAll("[data-open]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var d = btn.dataset;
      $("d-photo").src = d.photo;
      $("d-photo").alt = "Foto: " + d.name;
      $("d-name").textContent = d.name;
      $("d-tagline").textContent = d.tagline;
      $("d-desc").textContent = d.desc;
      $("d-height").textContent = d.height;
      $("d-duration").textContent = d.duration;
      $("d-price").textContent = d.price;
      $("d-form").action = "/carrinho/adicionar/" + d.id + "/";
      dlg.showModal();
    });
  });

  // Fecha ao clicar fora da caixa
  dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
})();
