(function () {
  function dismissAlerts() {
    document.querySelectorAll('.alert').forEach(function (alert) {
      if (alert.dataset.persist === 'true') {
        return;
      }
      window.setTimeout(function () {
        if (alert.parentElement) {
          alert.classList.add('fade-out');
          window.setTimeout(function () {
            if (alert.parentElement) {
              alert.remove();
            }
          }, 250);
        }
      }, 5000);
    });
  }

  function closeSidebarOnOutsideClick() {
    var sidebar = document.getElementById('sidebar');
    if (!sidebar) {
      return;
    }
    document.addEventListener('click', function (event) {
      var toggle = document.getElementById('sidebarToggle');
      var clickedToggle = toggle && toggle.contains(event.target);
      if (!sidebar.contains(event.target) && !clickedToggle) {
        sidebar.classList.remove('open');
      }
    });
  }

  document.addEventListener('DOMContentLoaded', function () {
    dismissAlerts();
    closeSidebarOnOutsideClick();
  });
})();
