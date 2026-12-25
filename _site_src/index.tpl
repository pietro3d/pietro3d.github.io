<!doctype html>
<html lang="$code">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
  <title>$title</title>
  <meta name="description" content="$description">
  <meta name="theme-color" content="#061c1f">
  <meta name="robots" content="max-image-preview:large">
  <meta name="apple-itunes-app" content="app-id=6758113075">
  <link rel="canonical" href="$canonical">
  $alternates
  <link rel="icon" type="image/png" sizes="64x64" href="/assets/favicon.png">
  <link rel="apple-touch-icon" href="/assets/icon-512.png">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="Burraco 3D Master">
  <meta property="og:locale" content="$locale">
  <meta property="og:title" content="$title">
  <meta property="og:description" content="$description">
  <meta property="og:url" content="$canonical">
  <meta property="og:image" content="$root/assets/burraco-3d-master.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="675">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="preload" href="/assets/type/cormorantgaramond.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="/assets/css/master.css">
  <script type="application/ld+json">$schema</script>
  <script defer src="/assets/js/master.js"></script>
</head>
<body id="top">
  <a class="skip" href="#main">$skip</a>
  <header>
    <div class="wrap bar">
      <a class="brand" href="$path"><img src="/assets/picche.webp" width="50" height="50" alt="">Burraco 3D Master</a>
      <nav aria-label="$navigation" id="nav">
        <a href="#features">$game</a>
        <a href="#screens">$tables</a>
        <a href="#faq">$faq</a>
      </nav>
      <div class="actions">
        <details class="locale">
          <summary aria-label="$language">$globe $short $down</summary>
          <div>$languages</div>
        </details>
        <a class="cta" href="#download">$download $downloadIcon</a>
        <button class="menu" type="button" aria-expanded="false" aria-label="$menu" aria-controls="nav">$burger</button>
      </div>
    </div>
  </header>
  <main id="main">
    <section class="hero" aria-labelledby="headline">
      <img class="room" src="/assets/sala.webp" srcset="/assets/sala-1000.webp 1000w, /assets/sala.webp 1672w" sizes="(max-width: 720px) 170vw, 100vw" alt="" width="1672" height="941" fetchpriority="high">
      <div class="wrap copy">
        <h1 id="headline">$line1<br>$line2</h1>
        <p>$intro</p>
        <div class="stores" id="download">
          <a href="$ios"><img src="/assets/store/ios-$code.svg" height="40" width="$badgeWidth" alt="$appStore"></a>
          <a class="google" href="$android"><img src="/assets/store/play-$code.png" width="646" height="250" alt="$playStore"></a>
        </div>
      </div>
    </section>
    <section class="benefits" id="features" aria-label="$game">
      <div class="wrap">$featuresHtml</div>
    </section>
    <section class="gallery" id="screens" aria-labelledby="galleryTitle">
      <div class="wrap">
        <div class="picker">
          <h2 id="galleryTitle">$gallery</h2>
          <p>$galleryText</p>
          <div class="choices" role="group" aria-label="$tables">$choices</div>
          <div class="switcher" hidden>
            <button type="button" aria-label="$previous" data-step="-1">$left</button>
            <span class="surface" aria-live="polite" aria-atomic="true">$first</span>
            <button type="button" aria-label="$next" data-step="1">$right</button>
          </div>
        </div>
        <div class="preview">
          <a class="device" href="$firstUrl" aria-label="$zoom">
            <img id="shot" loading="lazy" src="$firstUrl" width="792" height="1628" alt="$shot · $first">
            <span>$expand</span>
          </a>
        </div>
      </div>
    </section>
    <section id="faq" class="wrap faq" aria-labelledby="questions">
      <h2 id="questions">$faqTitle</h2>
      <div>$accordion</div>
    </section>
  </main>
  <footer>
    <div class="wrap">
      <a class="brand" href="#top"><img src="/assets/picche.webp" loading="lazy" width="42" height="42" alt="">Burraco 3D Master</a>
      <a href="$ios" lang="en">App Store</a>
      <a href="$android" lang="en">Google Play</a>
      <a href="/privacy-policy.html">$privacy</a>
      <a href="#top" class="up" aria-label="$again">$up</a>
    </div>
  </footer>
  <dialog aria-label="$label">
    <button class="close" type="button" aria-label="$close" autofocus>$x</button>
    <img alt="" width="792" height="1628">
  </dialog>
</body>
</html>
