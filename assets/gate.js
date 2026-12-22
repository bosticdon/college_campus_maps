/* Hawk-Eye sign-in screen: Google sign-in, limited to one company domain.
   Temporary until company SSO is in place. It checks the sign-in in the browser only:
   it keeps casual visitors out, but it does not hide the files, which stay public on GitHub Pages. */
(() => {
  const CLIENT_ID = '677146476985-v53lvepl088dv6k5slbnue0e26qj8lo7.apps.googleusercontent.com';
  const DOMAIN = 'hawkeyeinnovations.com';
  const KEY = 'he_gate', HOURS = 12;
  const root = document.documentElement;
  const store = {
    get() { try { return JSON.parse(localStorage.getItem(KEY) || 'null'); } catch (e) { return null; } },
    set(v) { try { localStorage.setItem(KEY, JSON.stringify(v)); } catch (e) {} },
    clear() { try { localStorage.removeItem(KEY); } catch (e) {} }
  };
  const saved = store.get();
  if (saved && saved.until > Date.now() && saved.domain === DOMAIN) { window.heSignOut = signOut; return; }

  root.classList.add('he-locked');
  const css = document.createElement('style');
  css.textContent = `
html.he-locked, html.he-locked body { overflow: hidden !important; }
html.he-locked body { visibility: hidden; }
#he-gate { visibility: visible; }
#he-gate { position: fixed; inset: 0; z-index: 2147483647; display: flex; align-items: center; justify-content: center;
  background: #0b0d10; color: #f3f4f6; font: 15px/1.5 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }
#he-gate .box { width: min(380px, 88vw); text-align: center; }
#he-gate h1 { font-size: 22px; font-weight: 600; margin: 0 0 6px; }
#he-gate p { margin: 0 0 22px; color: #b6bcc6; }
#he-gate .he-btn { display: flex; justify-content: center; min-height: 44px; }
#he-gate .err { color: #ff8a65; margin: 16px 0 0; min-height: 1.5em; }
#he-gate .mark { width: 44px; height: 4px; background: #ff5c1a; margin: 0 auto 18px; border-radius: 2px; }`;
  document.head.appendChild(css);

  function decode(jwt) {
    const b = jwt.split('.')[1].replace(/-/g, '+').replace(/_/g, '/');
    return JSON.parse(decodeURIComponent(atob(b).split('').map(c => '%' + c.charCodeAt(0).toString(16).padStart(2, '0')).join('')));
  }
  function signOut() {
    store.clear();
    try { google.accounts.id.disableAutoSelect(); } catch (e) {}
    location.reload();
  }
  window.heSignOut = signOut;

  function build() {
    const g = document.createElement('div'); g.id = 'he-gate'; g.setAttribute('role', 'dialog'); g.setAttribute('aria-modal', 'true');
    g.innerHTML = `<div class="box"><div class="mark"></div><h1>Hawk-Eye SEC campus maps</h1>
      <p>Sign in with your @${DOMAIN} Google account to continue.</p><div class="he-btn" id="he-gate-btn"></div><div class="err" id="he-gate-err" role="alert"></div></div>`;
    document.body.appendChild(g);
    const err = m => { document.getElementById('he-gate-err').textContent = m; };
    if (/^PASTE_/.test(CLIENT_ID)) { err('Sign-in is not set up yet (no Google client ID).'); return; }
    const s = document.createElement('script'); s.src = 'https://accounts.google.com/gsi/client'; s.async = true;
    s.onerror = () => err('Could not reach Google sign-in. Check your connection and reload.');
    s.onload = () => {
      google.accounts.id.initialize({
        client_id: CLIENT_ID, hd: DOMAIN, auto_select: true, cancel_on_tap_outside: false,
        callback: r => {
          let c; try { c = decode(r.credential); } catch (e) { err('Sign-in failed. Please try again.'); return; }
          const ok = c.aud === CLIENT_ID && /accounts\.google\.com$/.test(c.iss) && c.exp * 1000 > Date.now()
            && c.email_verified && c.hd === DOMAIN && String(c.email).toLowerCase().endsWith('@' + DOMAIN);
          if (!ok) { err(`Only @${DOMAIN} accounts can open this site. You signed in as ${c.email || 'another account'}.`); return; }
          store.set({email: c.email, domain: DOMAIN, until: Date.now() + HOURS * 3600e3});
          root.classList.remove('he-locked'); g.remove();
        }
      });
      google.accounts.id.renderButton(document.getElementById('he-gate-btn'), {theme: 'filled_black', size: 'large', shape: 'pill', text: 'signin_with'});
      google.accounts.id.prompt();
    };
    document.head.appendChild(s);
  }
  if (document.body) build(); else document.addEventListener('DOMContentLoaded', build);
})();
