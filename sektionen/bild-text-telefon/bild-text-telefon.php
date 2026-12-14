<?php
/**
 * Sektion «Bild und Text – Bild links mit Telefon»
 * Figma: Desktop 276:7308 · Mobile 276:7326 · Wide 294:9722
 *
 * get_template_part( 'template-parts/sektionen/bild-text-telefon', null, [
 *   'bild'         => 123,                        // Attachment-ID
 *   'tag'          => 'Wenn es schnell gehen muss',
 *   'titel'        => "Wir sind für Sie da –\nauch kurzfristig.",   // \n = Zeilenumbruch (nur Desktop)
 *   'text'         => '…',
 *   'telefon'      => [                          // leer = keine Telefon-Box
 *     'label'  => 'Direkt erreichbar',
 *     'nummer' => '061 756 33 44',
 *     'zeiten' => 'Sekretariat: Mo–Mi 08.30–12.00 und 14.00–16.30 Uhr',
 *   ],
 *   'button_label' => 'Entlastungszimmer anfragen',
 *   'button_url'   => '/…/',
 * ] );
 *
 * Benötigt: bild-text-telefon.css, komponenten/tag, komponenten/button.
 */
$a = wp_parse_args( $args ?? [], [
	'bild'         => 0,
	'tag'          => '',
	'titel'        => '',
	'text'         => '',
	'telefon'      => [],
	'button_label' => '',
	'button_url'   => '',
] );
$titel = implode( ' <br>', array_map( 'esc_html', explode( "\n", $a['titel'] ) ) );
?>
<section class="ib-sektion ib-s-btt" data-flaeche="dunkel">
  <div class="ib-s-btt__inhalt">
    <div class="ib-bild ib-s-btt__bild" data-ib-reveal="links">
      <?php echo wp_get_attachment_image( $a['bild'], 'large', false, [ 'loading' => 'lazy', 'sizes' => '(min-width: 1024px) 50vw, 100vw', 'data-ib-parallax' => '' ] ); ?>
    </div>
    <div class="ib-s-btt__text" data-ib-stagger>
    <?php if ( $a['tag'] ) : ?><div data-ib-item><?php get_template_part( 'template-parts/komponenten/tag', null, [ 'text' => $a['tag'], 'ton' => 'invers' ] ); ?></div><?php endif; ?>
    <h2 class="ib-h2 ib-s-btt__titel" data-ib-split><?php echo $titel; // bereits escaped ?></h2>
    <?php if ( $a['text'] ) : ?><p class="ib-body ib-s-btt__body" data-ib-item><?php echo wp_kses_post( $a['text'] ); ?></p><?php endif; ?>
    <?php if ( $a['telefon'] ) :
      $t = wp_parse_args( $a['telefon'], [ 'label' => '', 'nummer' => '', 'zeiten' => '' ] ); ?>
      <div class="ib-s-btt__telefon" data-ib-item>
        <?php if ( $t['label'] ) : ?><p class="ib-s-btt__telefon-label"><?php echo esc_html( $t['label'] ); ?></p><?php endif; ?>
        <a class="ib-s-btt__nummer" href="tel:<?php echo esc_attr( preg_replace( '/[^+\d]/', '', $t['nummer'] ) ); ?>"><?php echo esc_html( $t['nummer'] ); ?></a>
        <?php if ( $t['zeiten'] ) : ?><p class="ib-s-btt__zeiten"><?php echo esc_html( $t['zeiten'] ); ?></p><?php endif; ?>
      </div>
    <?php endif; ?>
    <?php if ( $a['button_label'] ) : ?>
      <div data-ib-item><?php get_template_part( 'template-parts/komponenten/button', null, [ 'label' => $a['button_label'], 'url' => $a['button_url'] ] ); ?></div>
    <?php endif; ?>
    </div>
  </div>
</section>
