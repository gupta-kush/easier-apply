(function () {
  'use strict';

  // React tracks input state internally. Setting `.checked = false` directly
  // is silently overwritten on the next render. Use the native setter +
  // dispatch input/change so React's onChange handler fires and the store updates.
  const nativeCheckedSetter = Object.getOwnPropertyDescriptor(
    window.HTMLInputElement.prototype,
    'checked'
  ).set;

  function isFollowCheckbox(input) {
    if (!input || input.type !== 'checkbox') return false;

    const haystack = [
      input.id,
      input.name,
      input.getAttribute('aria-label') || '',
      input.getAttribute('data-test-text-selectable-option__input') || ''
    ].join(' ').toLowerCase();

    if (haystack.includes('follow')) return true;

    const wrappingLabel = input.closest('label');
    if (wrappingLabel && /\bfollow\b/i.test(wrappingLabel.textContent || '')) return true;

    if (input.id) {
      const linkedLabel = document.querySelector(`label[for="${CSS.escape(input.id)}"]`);
      if (linkedLabel && /\bfollow\b/i.test(linkedLabel.textContent || '')) return true;
    }

    return false;
  }

  function uncheck(input) {
    if (!input.checked) return;
    nativeCheckedSetter.call(input, false);
    input.dispatchEvent(new Event('input', { bubbles: true }));
    input.dispatchEvent(new Event('change', { bubbles: true }));
  }

  function handle(input) {
    if (isFollowCheckbox(input)) uncheck(input);
  }

  function scan(root) {
    const scope = root && root.querySelectorAll ? root : document;
    scope.querySelectorAll('input[type="checkbox"]').forEach(handle);
  }

  const observer = new MutationObserver(mutations => {
    for (const m of mutations) {
      if (m.type === 'childList') {
        m.addedNodes.forEach(node => {
          if (node.nodeType !== 1) return;
          if (node.matches && node.matches('input[type="checkbox"]')) handle(node);
          if (node.querySelectorAll) scan(node);
        });
      } else if (m.type === 'attributes' && m.target.matches && m.target.matches('input[type="checkbox"]')) {
        handle(m.target);
      }
    }
  });

  function start() {
    observer.observe(document.documentElement, {
      childList: true,
      subtree: true,
      attributes: true,
      attributeFilter: ['checked', 'aria-checked']
    });
    scan(document);
  }

  if (document.documentElement) start();
  else document.addEventListener('readystatechange', start, { once: true });
})();
