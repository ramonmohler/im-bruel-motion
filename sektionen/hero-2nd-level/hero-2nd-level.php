<?php
/**
 * Sektion «Hero 2nd Level» (Figma: «Seiteneinstieg»)
 * Figma: Desktop 276:5841 · Mobile 276:5822 · Wide 294:10228
 *
 * get_template_part( 'template-parts/sektionen/hero-2nd-level', null, [
 *   'titel'      => 'Zuhause im Brüel',
 *   'lead'       => 'Wohnen, wo das Leben weitergeht – …',
 *   'medien'     => 'bild',      // bild | keine
 *   'bild'       => 123,         // Attachment-ID
 *   'kennzahlen' => [            // nur bei medien = bild; leer = «Kennzahlen anzeigen» aus
 *     [ 'wert' => 160, 'bez' => 'Mitarbeitende' ],
 *     [ 'wert' => 12,  'bez' => 'Nationen' ],
 *     [ 'wert' => 7,   'bez' => 'Lehrberufe' ],
 *   ],
 *   'flaeche'    => 'creme',      // creme | creme-warm
 * ] );
 *
 * Benötigt: hero-2nd-level.css, komponenten/sektionskopf, komponenten/kennzahlen.
 */
$a = wp_parse_args( $args ?? [], [
	'titel'      => '',
	'lead'       => '',
	'medien'     => 'bild',
	'bild'       => 0,
	'kennzahlen' => [],
	'flaeche'    => 'creme',
] );
?>
<section class="ib-sektion ib-s-einstieg" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-einstieg__kopf">
    <?php get_template_part( 'template-parts/komponenten/sektionskopf', null, [ 'typ' => 'seitentitel', 'titel' => $a['titel'], 'zentriert' => true ] ); ?>
  </div>
  <?php if ( $a['lead'] ) : ?>
    <p class="ib-s-einstieg__lead" data-ib-reveal><?php echo wp_kses_post( $a['lead'] ); ?></p>
  <?php endif; ?>

  <?php if ( $a['medien'] === 'bild' && $a['bild'] ) : ?>
    <div class="ib-s-einstieg__medien">
      <div class="ib-s-einstieg__bildgruppe">
        <div class="ib-bild ib-s-einstieg__bild" data-ib-reveal="scale">
          <?php echo wp_get_attachment_image( $a['bild'], 'full', false, [ 'loading' => 'eager', 'sizes' => '100vw', 'data-ib-parallax' => '' ] ); ?>
        </div>
        <?php if ( $a['kennzahlen'] ) get_template_part( 'template-parts/komponenten/kennzahlen', null, [ 'zahlen' => $a['kennzahlen'] ] ); ?>
      </div>
    </div>
  <?php endif; ?>
</section>
