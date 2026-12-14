<?php
/**
 * Sektion «Seiteneinstieg»
 * Figma: Desktop 276:5841 · Mobile 276:5822 · Wide 294:10228
 *
 * get_template_part( 'template-parts/sektionen/seiteneinstieg', null, [
 *   'titel'      => 'Zuhause im Brüel',
 *   'lead'       => 'Wohnen, wo das Leben weitergeht – …',
 *   'medien'     => 'bild',      // bild | bild-karte | keine  (Figma «Bild anzeigen» / «Bild mit Karte anzeigen»)
 *   'bild'       => 123,         // Attachment-ID
 *   'kennzahlen' => [            // nur bei medien = bild; leer = «Kennzahlen anzeigen» aus
 *     [ 'wert' => 160, 'bez' => 'Mitarbeitende' ],
 *     [ 'wert' => 12,  'bez' => 'Nationen' ],
 *     [ 'wert' => 7,   'bez' => 'Lehrberufe' ],
 *   ],
 *   'karte'      => [ 'titel' => '3 Zimmer', 'akzent' => 'frei', 'text' => '…', 'stand' => 'Stand heute', 'url' => '' ],
 *   'flaeche'    => 'creme',      // creme | creme-warm
 * ] );
 *
 * Benötigt: seiteneinstieg.css, komponenten/sektionskopf, komponenten/kennzahlen.
 */
$a = wp_parse_args( $args ?? [], [
	'titel'      => '',
	'lead'       => '',
	'medien'     => 'bild',
	'bild'       => 0,
	'kennzahlen' => [],
	'karte'      => [],
	'flaeche'    => 'creme',
] );
$k = $a['karte'] ? wp_parse_args( $a['karte'], [ 'titel' => '', 'akzent' => '', 'text' => '', 'stand' => '', 'url' => '' ] ) : null;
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
  <?php elseif ( $a['medien'] === 'bild-karte' && $a['bild'] ) : ?>
    <div class="ib-s-einstieg__medien">
      <div class="ib-s-einstieg__bildkarte" data-ib-reveal="scale">
        <div class="ib-bild">
          <?php echo wp_get_attachment_image( $a['bild'], 'full', false, [ 'loading' => 'eager', 'sizes' => '100vw', 'data-ib-parallax' => '' ] ); ?>
        </div>
        <?php if ( $k ) :
          $tag = $k['url'] ? 'a' : 'div'; ?>
          <<?php echo $tag; ?> class="ib-s-einstieg__karte"<?php echo $k['url'] ? ' href="' . esc_url( $k['url'] ) . '"' : ''; ?>>
            <p class="ib-s-einstieg__karte-titel"><?php echo esc_html( $k['titel'] ); ?><?php if ( $k['akzent'] ) : ?> <em><?php echo esc_html( $k['akzent'] ); ?></em><?php endif; ?></p>
            <?php if ( $k['text'] ) : ?><p class="ib-s-einstieg__karte-text"><?php echo esc_html( $k['text'] ); ?></p><?php endif; ?>
            <?php if ( $k['stand'] ) : ?><p class="ib-s-einstieg__stand"><?php echo esc_html( $k['stand'] ); ?></p><?php endif; ?>
          </<?php echo $tag; ?>>
        <?php endif; ?>
      </div>
    </div>
  <?php endif; ?>
</section>
