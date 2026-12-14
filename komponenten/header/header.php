<?php
/**
 * Header – Hauptmenü über wp_nav_menu( 'hauptmenue' ).
 * Dem Menüpunkt «Spenden» im Backend die CSS-Klasse «ib-nav__link--spenden» geben.
 */
/* Menü-Links bekommen die Klasse ib-nav__link (Unterstrich-Animation) */
add_filter( 'nav_menu_link_attributes', function ( $atts ) { $atts['class'] = trim( ( $atts['class'] ?? '' ) . ' ib-nav__link' ); return $atts; } );

$menu = function () {
  wp_nav_menu( [
    'theme_location' => 'hauptmenue', 'container' => false, 'items_wrap' => '<ul role="list">%3$s</ul>',
    'fallback_cb' => false,
  ] );
};
?>
<header class="ib-header" data-ib-header>
  <a class="ib-header__logo" href="<?php echo esc_url( home_url( '/' ) ); ?>" aria-label="<?php bloginfo( 'name' ); ?> – Startseite">
    <img src="<?php echo esc_url( get_theme_file_uri( 'assets/img/logo-dunkel.svg' ) ); ?>" alt="">
  </a>
  <nav class="ib-header__nav" aria-label="Hauptnavigation">
    <?php $menu(); ?>
    <button class="ib-schrift-btn" type="button" data-ib-schrift><small>A</small>A</button>
    <a class="ib-btn ib-btn--akzent ib-btn--klein" href="<?php echo esc_url( home_url( '/kontakt/' ) ); ?>">Kontakt</a>
  </nav>
  <div class="ib-header__aktionen ib-header__aktionen--mobil">
    <button class="ib-schrift-btn" type="button" data-ib-schrift><small>A</small>A</button>
    <a class="ib-btn ib-btn--akzent ib-btn--klein" href="<?php echo esc_url( home_url( '/kontakt/' ) ); ?>">Kontakt</a>
    <button class="ib-burger" type="button" data-ib-menue-toggle aria-controls="ib-menue" aria-expanded="false" aria-label="Menü öffnen"><span></span><span></span></button>
  </div>
  <nav class="ib-menue-mobil" id="ib-menue" aria-label="Hauptnavigation mobil"><?php $menu(); ?></nav>
</header>
