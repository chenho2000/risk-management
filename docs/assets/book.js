// A tab-scoped object URL keeps the textbook off the server and out of storage.
(() => {
  let book;
  const page = document.getElementById('page');
  const picker = page ? document.querySelector('input[type=file]') : document.createElement('input');
  picker.type = 'file';
  picker.accept = 'application/pdf,.pdf';
  let target;

  function selectPage(hash) {
    target = /^#page=\d+$/.test(hash) ? hash : '#page=1';
    if (page) page.textContent = 'PDF · ' + target.slice(6);
  }

  function openBook() {
    if (page) {
      location.assign(book + target);
    } else {
      window.open(book + target, '_blank', 'noopener');
    }
  }

  picker.addEventListener('change', () => {
    const file = picker.files[0];
    if (!file) return;
    if (file.type !== 'application/pdf' && !/\.pdf$/i.test(file.name)) {
      alert('请选择 PDF / Please choose a PDF.');
      return;
    }
    book = URL.createObjectURL(file);
    openBook();
  });

  if (page) {
    selectPage(location.hash);
    window.addEventListener('hashchange', () => selectPage(location.hash));
    return;
  }

  document.addEventListener('click', event => {
    const link = event.target.closest('a[href*="book.html#page="]');
    if (!link || event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    selectPage(link.hash);
    if (book) openBook();
    else picker.click();
  });
})();
