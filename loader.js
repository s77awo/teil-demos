/* Teil Brand Toolkit demo loader.
   Every Squarespace demo page holds the same code block:
     <div id="teil-demo"></div>
     <script src="https://s77awo.github.io/teil-demos/loader.js"></script>
   The page address picks the demo: /brand-toolkit-gilmartins loads
   demos/gilmartins.html from this site. */
(function () {
  var base = (document.currentScript && document.currentScript.src || '').replace(/loader\.js.*$/, '') || 'https://s77awo.github.io/teil-demos/';
  var m = location.pathname.match(/brand-toolkit-([a-z0-9-]+)/i);
  var slug = (document.getElementById('teil-demo') || {}).getAttribute ? (document.getElementById('teil-demo').getAttribute('data-demo') || (m && m[1])) : (m && m[1]);
  var host = document.getElementById('teil-demo');
  if (!host) { host = document.createElement('div'); host.id = 'teil-demo'; (document.currentScript ? document.currentScript.parentNode : document.body).appendChild(host); }
  if (!slug) { host.textContent = 'Demo not found.'; return; }
  fetch(base + 'demos/' + slug.toLowerCase() + '.html', { cache: 'no-cache' })
    .then(function (r) { if (!r.ok) throw new Error(r.status); return r.text(); })
    .then(function (html) {
      host.innerHTML = html;
      /* scripts set through innerHTML do not run: replace each, in order */
      var olds = Array.prototype.slice.call(host.querySelectorAll('script'));
      olds.forEach(function (o) {
        var n = document.createElement('script');
        for (var i = 0; i < o.attributes.length; i++) n.setAttribute(o.attributes[i].name, o.attributes[i].value);
        if (o.src) n.async = false; else n.text = o.textContent;
        o.parentNode.replaceChild(n, o);
      });
      [0, 300, 1200, 2500].forEach(function (t) { setTimeout(function () { window.dispatchEvent(new Event('resize')); }, t); });
    })
    .catch(function () { host.textContent = 'This demo could not be loaded. Please refresh the page.'; });
})();
