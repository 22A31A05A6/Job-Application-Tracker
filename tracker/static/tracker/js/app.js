// Job Application Tracker — frontend behavior
// Handles: debounced live search/filtering (AJAX partial refresh)
// and inline status updates from the dashboard table.

(function () {
  function getCookie(name) {
    const value = `; ${document.cookie}`;
    const parts = value.split(`; ${name}=`);
    if (parts.length === 2) return parts.pop().split(';').shift();
    return null;
  }

  const csrftoken = getCookie('csrftoken');

  function debounce(fn, delay) {
    let timer = null;
    return function (...args) {
      clearTimeout(timer);
      timer = setTimeout(() => fn.apply(this, args), delay);
    };
  }

  function initLiveFilter() {
    const form = document.getElementById('filter-form');
    const tableContainer = document.getElementById('table-container');
    if (!form || !tableContainer) return;

    const searchInput = document.getElementById('search-input');
    const statusFilter = document.getElementById('status-filter');
    const remoteFilter = document.getElementById('remote-filter');
    const sortFilter = document.getElementById('sort-filter');

    function refresh() {
      const params = new URLSearchParams(new FormData(form));
      params.set('partial', '1');

      fetch(`${window.TRACKER_DASHBOARD_URL}?${params.toString()}`, {
        headers: { 'X-Requested-With': 'XMLHttpRequest' },
      })
        .then((res) => res.text())
        .then((html) => {
          tableContainer.innerHTML = html;
          bindStatusSelects();
          const newUrl = `${window.location.pathname}?${new URLSearchParams(new FormData(form)).toString()}`;
          window.history.replaceState({}, '', newUrl);
        })
        .catch(() => {
          // Fall back to a full form submit if the AJAX request fails.
          form.submit();
        });
    }

    const debouncedRefresh = debounce(refresh, 300);

    if (searchInput) searchInput.addEventListener('input', debouncedRefresh);
    if (statusFilter) statusFilter.addEventListener('change', refresh);
    if (remoteFilter) remoteFilter.addEventListener('change', refresh);
    if (sortFilter) sortFilter.addEventListener('change', refresh);

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      refresh();
    });
  }

  function bindStatusSelects() {
    document.querySelectorAll('.status-select').forEach((select) => {
      select.addEventListener('change', function () {
        const appId = this.dataset.appId;
        const newStatus = this.value;

        fetch(`/applications/${appId}/quick-status/`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
            'X-CSRFToken': csrftoken,
          },
          body: `status=${encodeURIComponent(newStatus)}`,
        })
          .then((res) => res.json())
          .then((data) => {
            if (data.ok) {
              this.style.setProperty('--status-color', data.status_color);
            }
          })
          .catch(() => {
            // Silently ignore; the page still reflects the selected value.
          });
      });
    });
  }

  document.addEventListener('DOMContentLoaded', () => {
    initLiveFilter();
    bindStatusSelects();
  });
})();
