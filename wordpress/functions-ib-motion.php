<?php
/**
 * Im Brüel Motion – Einbindung ins WordPress-Theme
 * ------------------------------------------------------------------
 * 1. Ordner kopieren:
 *      dist/ib-motion.css, dist/ib-motion.js, dist/icons.svg  → <theme>/assets/ib-motion/
 *      shared/img/logo-*.svg                                   → <theme>/assets/img/
 *      komponenten/<name>/<name>.php                           → <theme>/template-parts/komponenten/<name>.php
 *      sektionen/<name>/<name>.php                             → <theme>/template-parts/sektionen/<name>.php
 * 2. Diese Datei in functions.php einbinden:  require_once get_theme_file_path( 'inc/functions-ib-motion.php' );
 * 3. Schrift: Adobe-Fonts-Kit-ID unten eintragen (Calluna Sans). Ohne Kit greift Alegreya Sans.
 */

const IB_MOTION_GSAP = '3.13.0';
const IB_ADOBE_KIT   = ''; // z. B. 'abc1def' – leer = Fallback Alegreya Sans (Google Fonts)

add_action( 'wp_enqueue_scripts', function () {
  $uri = get_theme_file_uri( 'assets/ib-motion/' );
  $ver = wp_get_theme()->get( 'Version' );

  // Schrift
  if ( IB_ADOBE_KIT ) {
    wp_enqueue_style( 'ib-font', 'https://use.typekit.net/' . IB_ADOBE_KIT . '.css', [], null );
  } else {
    wp_enqueue_style( 'ib-font', 'https://fonts.googleapis.com/css2?family=Alegreya+Sans:wght@400;700&display=swap', [], null );
  }

  wp_enqueue_style( 'ib-motion', $uri . 'ib-motion.css', [ 'ib-font' ], $ver );

  // GSAP 3.13 – alle Plugins inkl. SplitText kostenlos. Alternativ lokal ausliefern (DSG: kein CDN).
  $cdn = 'https://cdn.jsdelivr.net/npm/gsap@' . IB_MOTION_GSAP . '/dist/';
  wp_enqueue_script( 'gsap', $cdn . 'gsap.min.js', [], IB_MOTION_GSAP, [ 'in_footer' => true, 'strategy' => 'defer' ] );
  wp_enqueue_script( 'gsap-st', $cdn . 'ScrollTrigger.min.js', [ 'gsap' ], IB_MOTION_GSAP, [ 'in_footer' => true, 'strategy' => 'defer' ] );
  wp_enqueue_script( 'gsap-split', $cdn . 'SplitText.min.js', [ 'gsap' ], IB_MOTION_GSAP, [ 'in_footer' => true, 'strategy' => 'defer' ] );
  wp_enqueue_script( 'ib-motion', $uri . 'ib-motion.js', [ 'gsap', 'gsap-st', 'gsap-split' ], $ver, [ 'in_footer' => true, 'strategy' => 'defer' ] );
} );

/* Vor dem ersten Paint: ib-js (Vorab-Ausblenden animierter Elemente) und Schriftgrösse setzen */
add_action( 'wp_head', function () {
  echo "<script>document.documentElement.classList.add('ib-js');try{if(localStorage.getItem('ib-font')==='lg')document.documentElement.classList.add('ib-font-lg')}catch(e){}</script>\n";
}, 1 );

/* Menü-Position für den Header */
add_action( 'after_setup_theme', function () {
  register_nav_menus( [ 'hauptmenue' => 'Hauptmenü' ] );
} );

/**
 * Icon ausgeben – Symbole aus dist/icons.svg (Figma «Icons», 16 × 16, currentColor).
 * ib_icon( 'pfeil-rechts' ) · ib_icon( 'plus', 'ib-icon ib-icon--plus' )
 */
function ib_icon( string $name, string $class = 'ib-icon' ): void {
  printf(
    '<svg class="%s" aria-hidden="true" focusable="false"><use href="%s#%s"/></svg>',
    esc_attr( $class ),
    esc_url( get_theme_file_uri( 'assets/ib-motion/icons.svg' ) ),
    esc_attr( $name )
  );
}
