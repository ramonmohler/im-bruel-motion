<?php
/**
 * Sektion «Bild mit Karte – kompakt»
 * Figma: Desktop 278:9198 · Mobile 278:9219 · Wide 294:9954
 *
 * get_template_part( 'template-parts/sektionen/bild-mit-karte-kompakt', null, [
 *   'bild'         => 123,                             // Attachment-ID
 *   'titel'        => "Pflege, die sich\nZeit nimmt.",  // \n = Zeilenumbruch
 *   'punkte'       => [                                // 'text' optional
 *     [ 'titel' => 'Fachlich und herzlich', 'text' => 'Pflege rund um die Uhr – …' ],
 *     [ 'titel' => 'Selbstbestimmt leben' ],
 *     [ 'titel' => 'Transparente Kosten' ],
 *   ],
 *   'button_label' => 'Beratung vereinbaren',
 *   'button_url'   => '/kontakt/',
 *   'flaeche'      => 'creme',                          // creme | creme-warm
 * ] );
 *
 * Benötigt: bild-mit-karte-kompakt.css, komponenten/button.
 */
$a = wp_parse_args( $args ?? [], [
	'bild'         => 0,
	'titel'        => '',
	'punkte'       => [],
	'button_label' => '',
	'button_url'   => '',
	'flaeche'      => 'creme',
] );
$titel = implode( ' <br>', array_map( 'esc_html', explode( "\n", $a['titel'] ) ) );
?>
<section class="ib-sektion ib-s-bmkk" data-flaeche="<?php echo esc_attr( $a['flaeche'] ); ?>">
  <div class="ib-s-bmkk__rahmen">
    <div class="ib-bild">
      <?php echo wp_get_attachment_image( $a['bild'], 'full', false, [ 'loading' => 'lazy', 'sizes' => '100vw', 'data-ib-parallax' => '' ] ); ?>
    </div>
    <div class="ib-s-bmkk__karte" data-ib-reveal="links" data-ib-stagger>
      <div class="ib-s-bmkk__oben">
        <h2 class="ib-h2 ib-s-bmkk__titel" data-ib-split><?php echo $titel; // bereits escaped ?></h2>
        <?php if ( $a['punkte'] ) : ?>
          <ul class="ib-s-bmkk__punkte" role="list">
            <?php foreach ( $a['punkte'] as $p ) : $p = wp_parse_args( $p, [ 'titel' => '', 'text' => '' ] ); ?>
              <li class="ib-s-bmkk__punkt" data-ib-item>
                <strong class="ib-s-bmkk__punkt-titel"><?php echo esc_html( $p['titel'] ); ?></strong>
                <?php if ( $p['text'] ) : ?><span class="ib-s-bmkk__punkt-text"><?php echo esc_html( $p['text'] ); ?></span><?php endif; ?>
              </li>
            <?php endforeach; ?>
          </ul>
        <?php endif; ?>
      </div>
      <?php if ( $a['button_label'] ) : ?>
        <div data-ib-item><?php get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button_label'], 'url' => $a['button_url'] ] ); ?></div>
      <?php endif; ?>
    </div>
  </div>
</section>
